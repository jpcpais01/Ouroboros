"""craftsman_T009_candidates: run the FIXED tools/pm_holdout.py `dry` (discovery only) on a candidate list; log every number to the ledger.
Each candidate was suggested by the heatmap (so each carries a selection bias: shrink!). MDE = minimum detectable edge on the sealed holdout, 80% power,
one-sided alpha 0.05/6 (Skeptic's m=6), assuming sealed SE = discovery SE * sqrt(20.4/6.8) (Polymarket holdout is ~6.8k markets vs 20.4k)."""
import json, subprocess, sys, numpy as np
from craftsman_T009_common import *
C = [
 ("K1 fav-long-lead YES", dict(venue="polymarket", price_col="p_s14", query="p_s14 >= 0.95 and p_s14 < 0.98", side="yes", resolution_haircut=0.0)),
 ("K1h same, 1% resolution haircut", dict(venue="polymarket", price_col="p_s14", query="p_s14 >= 0.95 and p_s14 < 0.98", side="yes", resolution_haircut=0.01)),
 ("K1b fav-long-lead YES p_s30", dict(venue="polymarket", price_col="p_s30", query="p_s30 >= 0.95 and p_s30 < 0.98", side="yes")),
 ("K2 longshot-NO lead30", dict(venue="polymarket", price_col="p_s30", query="p_s30 < 0.05", side="no")),
 ("K3 longshot-NO lead14", dict(venue="polymarket", price_col="p_s14", query="p_s14 < 0.05", side="no")),
 ("K3b longshot-NO lead7 (example)", dict(venue="polymarket", price_col="p_s7", query="p_s7 < 0.05", side="no")),
 ("K4 fav-overpriced lead3 NO", dict(venue="polymarket", price_col="p_s3", query="p_s3 >= 0.65 and p_s3 < 0.95", side="no")),
 ("K5 mid-price NO lead30", dict(venue="polymarket", price_col="p_s30", query="p_s30 >= 0.35 and p_s30 < 0.65", side="no")),
 ("K6 new-listing overpricing NO age3", dict(venue="polymarket", price_col="p_a3", query="p_a3 >= 0.35 and p_a3 < 0.95", side="no")),
 ("K6b same age1", dict(venue="polymarket", price_col="p_a1", query="p_a1 >= 0.35 and p_a1 < 0.95", side="no")),
 ("K6c same age7", dict(venue="polymarket", price_col="p_a7", query="p_a7 >= 0.35 and p_a7 < 0.95", side="no")),
 ("K6d age3, scheduled life>=14d", dict(venue="polymarket", price_col="p_a3", query="p_a3 >= 0.35 and p_a3 < 0.95 and life_sched_days >= 14", side="no")),
 ("K6e age3, half-spread 3c", dict(venue="polymarket", price_col="p_a3", query="p_a3 >= 0.35 and p_a3 < 0.95", side="no", half_spread=0.03)),
 ("K6f age3, half-spread 5c", dict(venue="polymarket", price_col="p_a3", query="p_a3 >= 0.35 and p_a3 < 0.95", side="no", half_spread=0.05)),
 ("K4e fav-overpriced lead3 NO, 3c", dict(venue="polymarket", price_col="p_s3", query="p_s3 >= 0.65 and p_s3 < 0.95", side="no", half_spread=0.03)),
 ("K4f crypto-style fav lead3 NO p>=.90", dict(venue="polymarket", price_col="p_s3", query="p_s3 >= 0.90 and p_s3 < 0.95", side="no")),
 ("K7 age30 10-35c NO", dict(venue="polymarket", price_col="p_a30", query="p_a30 >= 0.10 and p_a30 < 0.35", side="no")),
 ("K10 reverse-FLB: YES 10-35c lead1", dict(venue="polymarket", price_col="p_s1", query="p_s1 >= 0.10 and p_s1 < 0.35", side="yes")),
 ("K11 Manifold placebo: NO p<0.10 (final prob)", dict(venue="manifold", price_col="p_last", query="p_last < 0.10 and bettors >= 10", side="no")),
 ("K12 Manifold: YES p>=0.90 (final prob)", dict(venue="manifold", price_col="p_last", query="p_last >= 0.90 and bettors >= 10", side="yes")),
]
rows = []
for nm, s in C:
    s = dict(s); s.update(name=nm, hypothesis=nm, half_spread=s.get("half_spread", 0.01), stake="dollar", cluster="event", hold_days="auto", rf=0.04)
    json.dump(s, open("/tmp/cand.json", "w"))
    out = subprocess.run(["python3", "/home/user/Ouroboros/tools/pm_holdout.py", "dry", "/tmp/cand.json"], capture_output=True, text=True).stdout
    d = json.loads(out); r = d["rule"]
    if r.get("n", 0) == 0: print(nm, "empty"); continue
    se = (r["ci95"][1] - r["ci95"][0]) / 3.92; mde = (2.39 + 0.84) * se * np.sqrt(20.4 / 6.8)
    nl = r["null_price_equals_probability"]
    if "degenerate_bootstrap" in r: print("   DEGENERATE:", r["degenerate_bootstrap"])
    print("%-46s n=%5d G=%5d | net %+.4f [%+.4f,%+.4f] gross %+.4f cost %.4f | x2cost %+.4f | excess-null %+.4f [%+.4f,%+.4f] | matched-excess %+.4f | lockup %.1fd ann/cap-day %+.2f (ex rf %+.2f) | n_eff hhi %.0f profit %.0f top %.2f | MDE %.4f | excl(ask>=1) %d | warn %s" % (
        nm, r["n"], r["clusters"], r["mean_return_per_dollar"], *r["ci95"], r["gross_edge_per_dollar"], r["cost_per_dollar"], r["stress_cost_x2"]["mean_return_per_dollar"], nl["excess_over_null"], *nl["excess_ci95"],
        r["empirical_matched_null"]["excess_over_matched"], (r.get("mean_lockup_days") or float("nan")), r.get("annualised_per_capital_day") or float("nan"), r.get("annualised_excess_over_rf") or float("nan"), r["n_eff_hhi"], r["n_eff_profit"], r["top_cluster_share_of_abs_profit"], mde, d["n_selected_not_tradable_ask_ge_1"], d["warnings"]))
    zz = nl["excess_over_null"] / ((nl["excess_ci95"][1] - nl["excess_ci95"][0]) / 3.92)
    log_row(family="candidate", id="K." + nm, desc="pm_holdout dry: net return per $ (dollar stake, 1c half-spread)", n=r["n"], n_clusters=r["clusters"], estimate=r["mean_return_per_dollar"], lo95=r["ci95"][0], hi95=r["ci95"][1], stat=zz,
            pvalue=2 * stats_norm_sf(abs(zz)) if False else None, note=f"gross {r['gross_edge_per_dollar']:.4f}; excess_over_null {nl['excess_over_null']:.4f} [{nl['excess_ci95'][0]:.4f},{nl['excess_ci95'][1]:.4f}]; cost x2 net {r['stress_cost_x2']['mean_return_per_dollar']:.4f}; MDE {mde:.4f}")
