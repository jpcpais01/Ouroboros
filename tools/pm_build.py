#!/usr/bin/env python3
"""pm_build: normalise the raw prediction-market data and SPLIT it by time into discovery and sealed holdout.

  python3 tools/pm_build.py [--holdout-frac 0.25]

Reads ~/pmdata/raw/*.jsonl, writes ~/pmdata/discovery/*.csv.gz and ~/pmdata/sealed/*.csv.gz (+ README.md, split.json).
Split rule: a market belongs to the holdout iff its END time (last price observation / close) is >= CUTOFF. The cutoff is
the (1 - holdout_frac) quantile of end times among Polymarket markets that have a price history. Same cutoff for every venue.
Snapshot columns (Polymarket): p_dN = last daily price observed at least N days before end (NaN if the market was younger),
p_fX = price at fraction X of the market's life, p_last = last price in the history (usually ~0 or ~1), life_days.
"""
import json, os, sys, math, argparse
import numpy as np, pandas as pd
HOME = os.path.expanduser("~/pmdata"); RAW = HOME + "/raw"
LEADS = [1, 2, 3, 7, 14, 30, 60, 90, 180]; FRACS = [0.05, 0.1, 0.25, 0.5, 0.75, 0.9]

def poly():
    hist = {}
    for l in open(f"{RAW}/poly_hist.jsonl"):
        d = json.loads(l); hist[d["id"]] = d["h"]
    rows = []
    for l in open(f"{RAW}/poly_markets.jsonl"):
        m = json.loads(l); h = hist.get(m["id"])
        if not h or len(h) < 3: continue
        try: op = [float(x) for x in json.loads(m["outcomePrices"])]; outs = json.loads(m["outcomes"])
        except Exception: continue
        if len(op) != 2 or outs[0].lower() != "yes": continue
        y = 1 if op[0] >= 0.99 else 0 if op[0] <= 0.01 else None  # drops 50-50 / unresolved / invalid
        if y is None or abs(sum(op) - 1) > 0.02: continue
        t = np.array([p[0] for p in h], float); p = np.array([p[1] for p in h], float)
        o = np.argsort(t); t, p = t[o], p[o]
        t0, t1 = t[0], t[-1]; life = (t1 - t0) / 86400
        r = dict(venue="polymarket", id=m["id"], event=(m.get("events") or [{}])[0].get("id") if m.get("events") else None,
                 category=m.get("category"), neg_risk=bool(m.get("negRisk")), fee_bps=m.get("fee"), fees_enabled=m.get("feesEnabled"),
                 volume=m.get("volumeNum"), question=(m.get("question") or "")[:140], t_start=int(t0), t_end=int(t1),
                 life_days=life, y=y, p_first=p[0], p_last=p[-1], n_obs=len(t))
        for d in LEADS:
            k = np.searchsorted(t, t1 - d * 86400, side="right") - 1
            r[f"p_d{d}"] = p[k] if k >= 0 else np.nan
        for f in FRACS:
            k = np.searchsorted(t, t0 + f * (t1 - t0), side="right") - 1
            r[f"p_f{int(f*100)}"] = p[max(k, 0)]
        rows.append(r)
    return pd.DataFrame(rows)

def manifold():
    rows = []
    for l in open(f"{RAW}/manifold_markets.jsonl"):
        m = json.loads(l)
        if not m.get("resolutionTime") or not m.get("createdTime"): continue
        end = (m.get("resolutionTime") or m.get("closeTime")) / 1000
        rows.append(dict(venue="manifold", id=m["id"], t_start=int(m["createdTime"] / 1000), t_end=int(end), y=1 if m["resolution"] == "YES" else 0,
                         p_last=m.get("probability"), volume=m.get("volume"), bettors=m.get("uniqueBettorCount"), mechanism=m.get("mechanism"),
                         question=(m.get("question") or "")[:140], life_days=(end - m["createdTime"] / 1000) / 86400))
    return pd.DataFrame(rows)

def kalshi():
    rows = []
    for l in open(f"{RAW}/kalshi_markets.jsonl"):
        m = json.loads(l)
        if m.get("result") not in ("yes", "no") or m.get("market_type") != "binary" or m.get("mve_collection_ticker"): continue
        f = lambda k: float(m[k]) if m.get(k) not in (None, "") else np.nan
        ct = pd.Timestamp(m["close_time"]).timestamp(); ot = pd.Timestamp(m["open_time"]).timestamp() if m.get("open_time") else np.nan
        rows.append(dict(venue="kalshi", id=m["ticker"], event=m.get("event_ticker"), t_start=ot, t_end=ct, y=1 if m["result"] == "yes" else 0,
                         p_last=f("last_price_dollars"), prev_price=f("previous_price_dollars"), volume=f("volume_fp"), open_interest=f("open_interest_fp"),
                         question=(m.get("title") or "")[:140], life_days=(ct - ot) / 86400))
    return pd.DataFrame(rows)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--holdout-frac", type=float, default=0.25); a = ap.parse_args()
    P, M, K = poly(), manifold(), kalshi()
    cut = float(np.quantile(P["t_end"], 1 - a.holdout_frac)); cut = math.floor(cut / 86400) * 86400
    os.makedirs(HOME + "/discovery", exist_ok=True); os.makedirs(HOME + "/sealed", exist_ok=True)
    for name, df in (("polymarket", P), ("manifold", M), ("kalshi", K)):
        ho = df["t_end"] >= cut
        df[~ho].to_csv(f"{HOME}/discovery/{name}.csv.gz", index=False); df[ho].to_csv(f"{HOME}/sealed/{name}.csv.gz", index=False)
        print(name, "discovery", int((~ho).sum()), "sealed", int(ho.sum()))
    json.dump({"cutoff_unix": cut, "cutoff_utc": pd.Timestamp(cut, unit="s").isoformat(), "holdout_frac": a.holdout_frac}, open(HOME + "/split.json", "w"))
    print("cutoff", pd.Timestamp(cut, unit="s"))
