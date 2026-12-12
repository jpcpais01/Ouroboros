#!/usr/bin/env python3
"""pm_holdout: the ONLY sanctioned way to touch the sealed holdout. Every call is logged (the shot count is the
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

def evaluate(spec, where):
    df = pd.read_csv(f"{HOME}/{where}/{spec['venue']}.csv.gz", low_memory=False); pc = spec["price_col"]; df = df[df[pc].notna()].copy(); stake = spec.get("stake", "dollar"); rf = spec.get("rf", 0.04)
    ckey = spec.get("cluster", "event"); cl = df[ckey].fillna(df["id"]).astype(str).values if ckey in df else df["id"].astype(str).values
    df["_cl"] = cl; sel_mask = df.index.isin(df.query(spec["query"], engine="python").index) if spec.get("query") else np.ones(len(df), bool)
    T_all = trade_table(df, spec); okm = T_all["ok"].values; sel = sel_mask & okm
    out = {"warnings": [], "n_selected_not_tradable_ask_ge_1": int((sel_mask & ~okm).sum())}
    bad = lookahead_cols(spec)
    if bad: out["warnings"].append(f"LOOK-AHEAD columns used: {bad} (the sealed `run` will refuse this spec)")
    if sel.sum() == 0: out["rule"] = {"n": 0}; return out
    d = df[sel]; T = T_all[sel]; u = stake_units(T, stake); u_other = stake_units(T, "contract" if stake == "dollar" else "dollar")
    inv_all = pd.factorize(df["_cl"])[0]; inv_s, uniq = pd.factorize(d["_cl"]); G = len(uniq)
    rule = {"n": int(len(d)), "clusters": int(G), "stake": stake}; rule.update(ratio_block(T, u, inv_s, G, stake, rf))
    o = ratio_block(T, u_other, inv_s, G, stake, rf); rule["other_stake"] = {"stake": "contract" if stake == "dollar" else "dollar", "mean_return_per_dollar": o["mean_return_per_dollar"], "ci95": o["ci95"]}
    # concentration / effective sample size
    prof = u * T["net"].values; cs = np.bincount(inv_s, prof, G); ng = np.bincount(inv_s)
    rule["n_eff_hhi"] = float(len(d) ** 2 / (ng ** 2).sum()); rule["n_eff_profit"] = float((np.abs(cs).sum()) ** 2 / max((cs ** 2).sum(), 1e-12))
    rule["top_cluster_share_of_abs_profit"] = float(np.abs(cs).max() / max(np.abs(cs).sum(), 1e-12))
    # stress: spread and fee doubled
    T2 = trade_table(d, spec, mult=2.0); u2 = stake_units(T2, stake); r2 = boot(u2 * T2["net"].values, u2 * T2["cap"].values, inv_s, G, B=1000, seed=4)
    rule["stress_cost_x2"] = {"mean_return_per_dollar": r2[0], "ci95": [r2[1], r2[2]]}
    # (1) MODEL null "price = probability": a fair-price bettor earns pside*(1-h) - cap per contract, i.e. minus the costs. Excess = realised - null = calibration deviation.
    capital = u * T["cap"].values; null_net = T["pside"].values * (1 - spec.get("resolution_haircut", 0.0)) - T["cap"].values
    ex0 = boot(prof - u * null_net, capital, inv_s, G, B=2000, seed=7)
    # (2) EMPIRICAL matched null: the same cost model on the NON-selected markets of the venue with the same side price (fixed bins) x calendar quarter; cells with < 10
    #     non-selected markets fall back to the model null (a rule that takes a whole price band has no unselected twins: then (2) = (1)).
    edges = [0, .02, .05, .10, .20, .35, .50, .65, .80, .90, .95, .98, .99, 1.0001]; pbin = np.digitize(T_all["pside"].values, edges)
    qcol = "t_start" if "t_start" in df else "t_end"; quarter = pd.to_datetime(df[qcol], unit="s").dt.to_period("Q").astype(str).values
    cell = np.array([f"{a}|{b}" for a, b in zip(pbin, quarter)]); per_dollar = (T_all["net"] / T_all["cap"]).values; unsel = (~sel_mask) & okm
    g = pd.DataFrame({"cell": cell[unsel], "r": per_dollar[unsel]}).groupby("cell").r.agg(["mean", "size"]); nsel_cell = pd.Series(cell[sel]).value_counts(); g = g[(g["size"] >= 10) & (g["size"] >= 0.5 * nsel_cell.reindex(g.index).fillna(1).values)]
    m_emp = pd.Series(cell[sel]).map(g["mean"]).values; fb = np.isnan(m_emp); m_null = null_net / T["cap"].values; m = np.where(fb, m_null, m_emp)
    ex1 = boot(prof - m * capital, capital, inv_s, G, B=2000, seed=5)
    rule["null_price_equals_probability"] = {"expected_return_per_dollar_under_null": float((u * null_net).sum() / capital.sum()), "excess_over_null": ex0[0], "excess_ci95": [ex0[1], ex0[2]],
                                             "note": "excess = realised net - (pside*(1-h) - cost); = gross edge net of the haircut; THIS is the test of 'the rule beats a fair price'"}
    rule["empirical_matched_null"] = {"matched_return_per_dollar": float((m * capital).sum() / capital.sum()), "excess_over_matched": ex1[0], "excess_ci95": [ex1[1], ex1[2]],
                                      "share_selected_using_model_fallback": float(fb.mean()), "n_unselected_in_universe": int(unsel.sum()),
                                      "note": "matched on side-price bin x quarter among NON-selected markets (same costs); falls back to the model null where no twins exist"}
    # degenerate-bootstrap guard: when (almost) every selected market wins or loses the percentile bootstrap collapses; report an exact bound on the failure rate
    nlose = int((T["win"].values == 0).sum()); nwin = int((T["win"].values == 1).sum())
    if nlose < 5 or nwin < 5:
        k_cl = int(np.unique(inv_s[T["win"].values == (1 if nwin < 5 else 0)]).size) if min(nlose, nwin) > 0 else 0
        rare = "losses" if nlose < 5 else "wins"; f_up = 1 - 0.05 ** (1.0 / G) if k_cl == 0 else None
        rule["degenerate_bootstrap"] = {"rare_outcome": rare, "n_rare": min(nlose, nwin), "upper95_rare_rate_if_zero_clusters": f_up,
                                        "note": "percentile bootstrap CI above is NOT reliable here (rule of three: 0 rare outcomes in G clusters => rate <= 1-0.05^(1/G) at 95%)"}
        if rare == "losses" and f_up is not None:
            wr = float(((1 - spec.get("resolution_haircut", 0.0)) - T["cap"].values).mean() / T["cap"].values.mean())
            rule["degenerate_bootstrap"]["net_return_per_dollar_if_loss_rate_at_upper"] = float((1 - f_up) * wr - f_up)
    out["rule"] = rule
    # reference only: unconditional same-side baseline
    Tb = T_all[okm]; ub = stake_units(Tb, stake); inv_b = pd.factorize(df["_cl"][okm])[0]; rb = boot(ub * Tb["net"].values, ub * Tb["cap"].values, inv_b, inv_b.max() + 1, B=500, seed=6)
    out["baseline_all"] = {"n": int(len(Tb)), "mean_return_per_dollar": rb[0], "ci95": [rb[1], rb[2]], "note": "buy this side of EVERY market: reference only, NOT the null (use price_matched_null)"}
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["spec-example", "dry", "run"]); ap.add_argument("spec", nargs="?"); ap.add_argument("--session")
    a = ap.parse_args()
    if a.cmd == "spec-example": print(json.dumps(EX, indent=1)); sys.exit()
    spec = json.load(open(a.spec))
    if a.cmd == "dry": print(json.dumps(evaluate(spec, "discovery"), indent=1)); sys.exit()
    if not a.session: sys.exit("--session required for a holdout run")
    bad = lookahead_cols(spec)
    if bad: sys.exit(f"REFUSED (no shot spent): spec uses look-ahead columns {bad}. Use ex-ante clocks (p_s*, p_a*, end_sched, life_sched_days).")
    res = evaluate(spec, "sealed")
    log = f"{ROOT}/council/sessions/{a.session}/holdout_log.jsonl"
    shot = sum(1 for _ in open(log)) + 1 if os.path.exists(log) else 1
    rec = {"shot": shot, "utc": time.strftime("%Y-%m-%d %H:%M"), "spec": spec, "result": res}
    open(log, "a").write(json.dumps(rec) + "\n")
    print(f"HOLDOUT SHOT #{shot} (logged)"); print(json.dumps(res, indent=1))
