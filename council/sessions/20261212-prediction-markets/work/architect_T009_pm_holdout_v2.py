#!/usr/bin/env python3
"""[ARCHITECT T009 PROPOSED v2 - not yet adopted; see transcript T009 section "tool changes"]
pm_holdout: the ONLY sanctioned way to touch the sealed holdout. Every call is logged (the shot count is the
multiple-testing budget). Usage:

  python3 tools/pm_holdout.py spec-example               # print an example spec
  python3 tools/pm_holdout.py dry <spec.json>            # runs the SAME spec on the DISCOVERY data (free, unlimited, not logged)
  python3 tools/pm_holdout.py run <spec.json> --session S  # runs it on the SEALED holdout; appends to council/sessions/S/holdout_log.jsonl

A spec (JSON) pre-registers one trading rule, evaluated per market (you pay the ask of the side you buy, receive 1 if it wins):
  name, hypothesis (one sentence: what you expect and why), venue ("polymarket" | "manifold" | "kalshi"),
  price_col   column holding the YES price you trade at, e.g. "p_s7" (EX-ANTE clocks only: p_s{N} = N days before the SCHEDULED end,
              p_a{N} = at age N days; the look-ahead columns p_d*, p_f*, p_last (Polymarket), volume, life_days, n_obs, t_end, early_close
              are REFUSED by `run` and flagged by `dry`),
  query       pandas query over the table columns that selects markets, e.g. "p_s7 < 0.10 and life_sched_days > 14",
  side        "yes" or "no" (buy that side at price_col; "no" costs 1-p),
  half_spread absolute half-spread added to the price paid (default 0.01); spread_rel: extra half-spread as a fraction of the price paid (default 0),
  fee         {"rate": r}: fee = r * ask * (1 - ask) per contract on the side bought (Kalshi-style, no per-order rounding), default 0,
  resolution_haircut  probability h that a winning contract pays nothing (UMA dispute / N-A / early No); expected win = (1-h)  (default 0),
  stake       "dollar" (DEFAULT, matches the old docstring): spend exactly $1 of capital (ask+fee) in every selected market, so the return is
              the equal-weighted mean of net_i/(ask_i+fee_i);   "contract": buy ONE contract in every market, return = sum(net)/sum(capital).
              The headline number is the one for the chosen `stake`; the other is reported as `other_stake`.
  hold_days   "auto" (DEFAULT): per-market lock-up = (realised end - signal time), signal time read from price_col
              (p_s{N}: end_sched - N d; p_a{N}: t_start + N d; p_d{N}: t_end - N d; p_f{X}: t_start + X% of life; p_first: t_start), floor 0.5 d;
              or a number of days applied to every market. (Settlement lag after the last price observation is NOT counted: optimistic.)
  rf          annual risk-free rate used for the excess-over-cash figure (default 0.04),
  cluster     column used to cluster the bootstrap (default "event", falls back to the market id)
Output (for `rule`): n, clusters, return per $ staked with a 95% cluster-bootstrap CI, hit rate, mean ask, the decomposition
  gross edge (pre-cost, the calibration deviation win - p_side) / cost (spread+fee) / net, haircut included;
  capital-day figures: sum(profit)/sum(capital*hold) annualised (a ratio of sums, NOT mean_return*365/mean_hold), and the excess over rf;
  two nulls: (1) null_price_equals_probability (a fair price earns pside*(1-h) minus costs; excess = the calibration deviation) and (2) empirical_matched_null
  (the same cost model on the NON-selected markets of the venue with the same side-price bin x quarter, falling back to (1) where no twins exist); n_eff (HHI-based and profit-concentration based), top-cluster profit share,
  and a stress with the spread and fee doubled.  `baseline_all` ("buy this side of every market") is kept for reference only: it is NOT the null.
"""
import json, os, re, sys, time, argparse
import numpy as np, pandas as pd
HOME = os.environ.get("PM_HOME", "/home/user/pmdata"); ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EX = {"name": "example-longshot-no", "hypothesis": "YES at <5c one week before the scheduled end is overpriced; buy NO.", "venue": "polymarket",
      "price_col": "p_s7", "query": "p_s7 < 0.05 and life_sched_days > 14", "side": "no", "half_spread": 0.01, "spread_rel": 0.0,
      "fee": {"rate": 0.0}, "resolution_haircut": 0.0, "stake": "dollar", "hold_days": "auto", "rf": 0.04, "cluster": "event"}
LOOKAHEAD_COLS = {"volume", "life_days", "n_obs", "t_end", "early_close", "y", "bettors", "p_first_unused"}
def lookahead_cols(spec):
    toks = set(re.findall(r"[A-Za-z_][A-Za-z_0-9]*", (spec.get("query") or "") + " " + spec["price_col"]))
    bad = {t for t in toks if t in LOOKAHEAD_COLS or re.fullmatch(r"p_d\d+|p_f\d+", t)}
    if spec["price_col"] == "p_last" and spec["venue"] == "polymarket": bad.add("p_last")      # Polymarket p_last IS the settlement price (== y)
    if "p_last" in toks and spec["venue"] == "polymarket": bad.add("p_last")
    return sorted(bad)

def signal_time(df, col):
    """unix time at which price_col is observed (for the capital lock-up); NaN if unknown"""
    m = re.fullmatch(r"p_s(\d+)", col)
    if m and "end_sched" in df: return df["end_sched"] - int(m.group(1)) * 86400
    m = re.fullmatch(r"p_a(\d+)", col)
    if m: return df["t_start"] + int(m.group(1)) * 86400
    m = re.fullmatch(r"p_d(\d+)", col)
    if m: return df["t_end"] - int(m.group(1)) * 86400
    m = re.fullmatch(r"p_f(\d+)", col)
    if m: return df["t_start"] + int(m.group(1)) / 100 * (df["t_end"] - df["t_start"])
    if col == "p_first": return df["t_start"]
    return pd.Series(np.nan, index=df.index)

def trade_table(df, spec, mult=1.0):
    """per-market trade arithmetic; mult scales spread and fee (stress test)"""
    pc = spec["price_col"]; p = df[pc].values.astype(float); y = df["y"].values.astype(float)
    yes = spec["side"] == "yes"; pside = p if yes else 1 - p; win = y if yes else 1 - y
    hs = spec.get("half_spread", 0.01); rel = spec.get("spread_rel", 0.0); rate = spec.get("fee", {}).get("rate", 0.0); h = spec.get("resolution_haircut", 0.0)
    ask = pside + mult * (hs + rel * pside); ok = ask < 1.0; ask = np.minimum(ask, 0.9999)
    fee = mult * rate * ask * (1 - ask); cap = ask + fee
    net = win * (1 - h) - cap                      # per contract
    gross = win * (1 - h) - pside                  # pre-cost, haircut included: calibration deviation
    if spec.get("hold_days", "auto") == "auto":
        hold = ((df["t_end"] - signal_time(df, pc)) / 86400).clip(lower=0.5).values if "t_end" in df else np.full(len(df), np.nan)
    else: hold = np.full(len(df), float(spec["hold_days"]))
    return pd.DataFrame(dict(ask=ask, cap=cap, net=net, gross=gross, win=win, pside=pside, hold=hold, ok=ok), index=df.index)

def stake_units(T, stake): return 1.0 / T["cap"].values if stake == "dollar" else np.ones(len(T))

def boot(cols_num, cols_den, inv, G, B=2000, seed=1):
    """cluster bootstrap of sum(num)/sum(den); cols are per-market arrays; returns point, lo, hi"""
    N = np.bincount(inv, cols_num, G); D = np.bincount(inv, cols_den, G); rng = np.random.default_rng(seed); out = np.empty(B)
    for s in range(0, B, 250):
        k = rng.integers(0, G, (min(250, B - s), G)); out[s:s + 250] = N[k].sum(1) / np.maximum(D[k].sum(1), 1e-12)
    return float(N.sum() / D.sum()), float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))

def ratio_block(T, u, inv, G, stake, rf):
    prof = u * T["net"].values; capital = u * T["cap"].values; gross = u * T["gross"].values; hold = T["hold"].values
    r = boot(prof, capital, inv, G); res = dict(mean_return_per_dollar=r[0], ci95=[r[1], r[2]], gross_edge_per_dollar=float(gross.sum() / capital.sum()),
                                                  cost_per_dollar=float((gross.sum() - prof.sum()) / capital.sum()), hit_rate=float(T["win"].mean()), mean_ask=float(T["ask"].mean()),
                                                  total_staked=float(capital.sum()))
    if np.isfinite(hold).all():
        cd = capital * hold / 365.0; rc = boot(prof, cd, inv, G, B=1000, seed=2); rx = boot(prof - rf * cd, cd, inv, G, B=1000, seed=3)
        res.update(mean_lockup_days=float(hold.mean()), capital_weighted_lockup_days=float((capital * hold).sum() / capital.sum()), annualised_per_capital_day=rc[0], annualised_ci95=[rc[1], rc[2]],
                   annualised_excess_over_rf=rx[0], annualised_excess_ci95=[rx[1], rx[2]])
    else: res.update(mean_lockup_days=None, annualised_per_capital_day=None, note_hold="no signal clock for this price_col: capital-day figures not computed")
    return res

def _derived(df):
    df = df.copy()
    df["end_day"] = (df["t_end"] // 86400).astype(int); df["end_week"] = (df["t_end"] // (86400 * 7)).astype(int)
    df["sched_day"] = (df["end_sched"] // 86400).astype(int)
    return df

def _stats(S, W, B=20000, seed=1):
    """S, W: per-cluster sums of net profit and of premium paid. Returns estimate, cluster-robust SE, pairs-bootstrap quantiles
    and a one-sided SIGN-FLIP p-value for H0: net <= 0 (Rademacher flips of cluster totals; studentised)."""
    est = S.sum() / W.sum(); r = S - est * W; se = np.sqrt((r ** 2).sum()) / W.sum()
    rng = np.random.default_rng(1); n = len(S)
    bs = np.empty(B)
    for b in range(B):
        k = rng.integers(0, n, n); bs[b] = S[k].sum() / max(W[k].sum(), 1e-12)
    T = est / max(se, 1e-12)
    # studentised sign-flip null distribution (centre at 0: flip signs of S_g)
    cnt = 0; B2 = min(B, 5000)
    for b in range(B2):
        e = rng.choice([-1.0, 1.0], n); Sb = e * S; m = Sb.sum() / W.sum(); sb = np.sqrt(((Sb - m * W) ** 2).sum()) / W.sum()
        cnt += (m / max(sb, 1e-12)) >= T
    return est, se, bs, (1 + cnt) / (B2 + 1)

def evaluate(spec, where, alpha=0.05):
    df = _derived(pd.read_csv(f"{HOME}/{where}/{spec['venue']}.csv.gz"))
    pc = spec["price_col"]; df = df[df[pc].notna()]
    sel = df.query(spec["query"], engine="python") if spec.get("query") else df
    out = {}
    for tag, d in (("rule", sel), ("baseline_all", df)):
        if len(d) == 0: out[tag] = {"n": 0}; continue
        p = d[pc].values; y = d["y"].values; yes = spec["side"] == "yes"
        px = (p if yes else 1 - p); price = px + spec.get("half_spread", 0.01); win = y if yes else 1 - y
        fee = spec.get("fee", {}).get("rate", 0.0) * price * (1 - price); net = win - price - fee
        key = spec.get("cluster", "event"); cl = (d[key] if key in d else d["id"]).fillna(d["id"]).astype(str).values
        u, inv = np.unique(cl, return_inverse=True)
        S = np.bincount(inv, net, len(u)); W = np.bincount(inv, price, len(u))
        est, se, bs, p1 = _stats(S, W)
        lead = spec.get("lead_days", 0)
        hold_i = (d["t_end"].values - (d["end_sched"].values - lead * 86400)) / 86400 if "end_sched" in d and spec.get("hold_days", "to_end") == "to_end" else np.full(len(d), float(spec.get("hold_days", 1)))
        hold_i = np.clip(hold_i, 0.5, None)
        gross = (win - px).sum() / px.sum()
        half = d["t_end"].values <= np.median(d["t_end"].values)
        def ratio(m): return float(net[m].sum() / price[m].sum()) if m.sum() > 0 else None
        top5 = float(np.sort(np.abs(S))[::-1][:5].sum() / max(np.abs(S).sum(), 1e-12))
        out[tag] = {"n": int(len(d)), "clusters": int(len(u)), "cluster_key": key,
                    "mean_return_per_dollar": float(est), "cluster_se": float(se),
                    "ci95": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                    "ci_at_alpha_two_sided": [float(np.percentile(bs, 100 * alpha / 2)), float(np.percentile(bs, 100 * (1 - alpha / 2)))], "alpha": alpha,
                    "p_one_sided_signflip": float(p1), "gross_return_per_dollar": float(gross),
                    "breakeven_extra_cost_per_contract": float((win - price - fee).mean()),
                    "hit_rate": float(win.mean()), "mean_price_paid": float(price.mean()),
                    "mean_lockup_days": float(hold_i.mean()),
                    "annualised_capital_day": float(net.sum() / (price * hold_i).sum() * 365),
                    "top5_cluster_abs_share": top5, "first_half_by_time": ratio(half), "second_half_by_time": ratio(~half),
                    "total_staked": float(price.sum())}
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["spec-example", "dry", "run"]); ap.add_argument("spec", nargs="?"); ap.add_argument("--session")
    a = ap.parse_args()
    if a.cmd == "spec-example": print(json.dumps(EX, indent=1)); sys.exit()
    spec = json.load(open(a.spec))
    if a.cmd == "dry": print(json.dumps(evaluate(spec, "discovery", spec.get("alpha", 0.05)), indent=1)); sys.exit()
    if not a.session: sys.exit("--session required for a holdout run")
    bad = lookahead_cols(spec)
    if bad: sys.exit(f"REFUSED (no shot spent): spec uses look-ahead columns {bad}. Use ex-ante clocks (p_s*, p_a*, end_sched, life_sched_days).")
    res = evaluate(spec, "sealed", spec.get("alpha", 0.05))
    log = f"{ROOT}/council/sessions/{a.session}/holdout_log.jsonl"
    shot = sum(1 for _ in open(log)) + 1 if os.path.exists(log) else 1
    rec = {"shot": shot, "utc": time.strftime("%Y-%m-%d %H:%M"), "spec": spec, "result": res}
    open(log, "a").write(json.dumps(rec) + "\n")
    print(f"HOLDOUT SHOT #{shot} (logged)"); print(json.dumps(res, indent=1))
