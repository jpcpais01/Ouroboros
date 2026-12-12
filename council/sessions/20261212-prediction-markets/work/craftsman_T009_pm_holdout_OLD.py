#!/usr/bin/env python3
"""pm_holdout: the ONLY sanctioned way to touch the sealed holdout. Every call is logged (the shot count is the
multiple-testing budget). Usage:

  python3 tools/pm_holdout.py spec-example               # print an example spec
  python3 tools/pm_holdout.py dry <spec.json>            # runs the SAME spec on the DISCOVERY data (free, unlimited, not logged)
  python3 tools/pm_holdout.py run <spec.json> --session S  # runs it on the SEALED holdout; appends to council/sessions/S/holdout_log.jsonl

A spec (JSON) pre-registers one trading rule, evaluated per market, flat stake of 1 dollar-of-premium per market
(you pay the price p of the side you buy, receive 1 if it wins):
  name, hypothesis (one sentence: what you expect and why), venue ("polymarket" | "manifold" | "kalshi"),
  price_col   column holding the price you trade at, e.g. "p_s7"  (YES price in [0,1]),
  query       pandas query over the table columns that selects markets, e.g. "p_s7 < 0.10 and volume > 1e5 and life_sched_days > 14",
  side        "yes" or "no" (buy that side at price_col; "no" costs 1-p),
  half_spread slippage added to the price you pay (default 0.01),
  fee         {"rate": r}: fee = r * p * (1 - p) per contract on the side bought (Kalshi-style), default 0,
  hold_days   how long capital is locked: "to_end" (default, uses life_days minus the lead) or a number of days,
  lead_days   the N in price_col "p_dN", used for the capital lock-up (omit for p_fX columns),
  cluster     column used to cluster standard errors (default "event", falls back to the market id)
Output: n markets, n clusters, mean net profit per $1 staked with a 95% cluster-bootstrap CI, hit rate, mean lock-up,
annualised return (simple), and the same for the unconditional baseline "buy the same side of every market in the venue".
"""
import json, os, sys, time, argparse
import numpy as np, pandas as pd
HOME = os.environ.get("PM_HOME", "/home/user/pmdata"); ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EX = {"name": "example-longshot-no", "hypothesis": "YES at <5c one week before the end is overpriced; buy NO.", "venue": "polymarket",
      "price_col": "p_s7", "query": "p_s7 < 0.05 and volume > 100000 and life_sched_days > 14", "side": "no", "half_spread": 0.01,
      "fee": {"rate": 0.0}, "lead_days": 7, "cluster": "event"}

def evaluate(spec, where):
    df = pd.read_csv(f"{HOME}/{where}/{spec['venue']}.csv.gz")
    pc = spec["price_col"]; df = df[df[pc].notna()]
    base = df
    sel = df.query(spec["query"], engine="python") if spec.get("query") else df
    def pnl(d):
        p = d[pc].values; y = d["y"].values
        side_yes = spec["side"] == "yes"
        price = (p if side_yes else 1 - p) + spec.get("half_spread", 0.01)
        win = y if side_yes else 1 - y
        fee = spec.get("fee", {}).get("rate", 0.0) * price * (1 - price)
        net = win - price - fee
        return net / price, price, win          # return per $ staked
    out = {}
    for tag, d in (("rule", sel), ("baseline_all", base)):
        if len(d) == 0: out[tag] = {"n": 0}; continue
        r, price, win = pnl(d)
        cl = d[spec.get("cluster", "event")].fillna(d["id"]).astype(str).values if spec.get("cluster", "event") in d else d["id"].astype(str).values
        u, inv = np.unique(cl, return_inverse=True)
        # cluster bootstrap of the stake-weighted mean return = sum(net)/sum(price)
        net = r * price; S = np.bincount(inv, net, len(u)); W = np.bincount(inv, price, len(u))
        rng = np.random.default_rng(1); bs = []
        for _ in range(2000):
            k = rng.integers(0, len(u), len(u)); bs.append(S[k].sum() / max(W[k].sum(), 1e-12))
        lead = spec.get("lead_days", 0); hold = (d["life_days"].clip(lower=0) - lead).clip(lower=0.5).mean() if spec.get("hold_days", "to_end") == "to_end" else float(spec["hold_days"])
        mean = net.sum() / price.sum()
        out[tag] = {"n": int(len(d)), "clusters": int(len(u)), "mean_return_per_dollar": float(mean), "ci95": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                    "hit_rate": float(win.mean()), "mean_price_paid": float(price.mean()), "mean_lockup_days": float(hold), "annualised_simple": float(mean * 365 / max(hold, 0.5)),
                    "total_staked": float(price.sum())}
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["spec-example", "dry", "run"]); ap.add_argument("spec", nargs="?"); ap.add_argument("--session")
    a = ap.parse_args()
    if a.cmd == "spec-example": print(json.dumps(EX, indent=1)); sys.exit()
    spec = json.load(open(a.spec))
    if a.cmd == "dry": print(json.dumps(evaluate(spec, "discovery"), indent=1)); sys.exit()
    if not a.session: sys.exit("--session required for a holdout run")
    res = evaluate(spec, "sealed")
    log = f"{ROOT}/council/sessions/{a.session}/holdout_log.jsonl"
    shot = sum(1 for _ in open(log)) + 1 if os.path.exists(log) else 1
    rec = {"shot": shot, "utc": time.strftime("%Y-%m-%d %H:%M"), "spec": spec, "result": res}
    open(log, "a").write(json.dumps(rec) + "\n")
    print(f"HOLDOUT SHOT #{shot} (logged)"); print(json.dumps(res, indent=1))
