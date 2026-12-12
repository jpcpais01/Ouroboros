"""K6-all and K6-standalone gross by third of scheduled-end time and by start-quarter; power projection for the sealed set (240 end-days). Discovery only."""
import sys; sys.path.insert(0, "/home/user/Ouroboros/tools"); import pm_holdout as P, pandas as pd, numpy as np
from scipy.stats import norm
d = pd.read_csv("/home/user/pmdata/discovery/polymarket.csv.gz", low_memory=False); D = P.derived(d)
def S(q, ex="resolution"): return dict(name="x", hypothesis="x", venue="polymarket", price_col="p_a3", query=q, side="no", half_spread=0.02, exit=ex, cluster="end_day", alpha=0.05, tested={"mode": "resolution", "quantity": "gross"}, report_spreads=[0.02, 0.04])
q_all = "p_a3 >= 0.35 and p_a3 < 0.95"; q_sa = q_all + " and neg_risk == False"
qs = D.end_sched.quantile([0, 1/3, 2/3, 1]).values
for tag, q in (("K6-all", q_all), ("K6-standalone", q_sa)):
    print(tag)
    for i in range(3):
        sub = d[(d.end_sched >= qs[i]) & (d.end_sched <= qs[i + 1])]; r = P.report(sub, S(q), .05); b = r["hold_to_resolution"]
        print(f"  third {i+1} ({pd.to_datetime(qs[i],unit='s').date()}..{pd.to_datetime(qs[i+1],unit='s').date()}): n={r['n']} days={r['clusters']} gross={100*b['gross_per_dollar']:+.1f}% se={100*b['gross_se']:.1f} t={b['gross_t']:+.1f} net@2c={100*b['net_at_half_spread']['0.02']['net']:+.1f}%")
    r = P.report(d, S(q), .05); b = r["hold_to_resolution"]
    print("  full: gross %.1f%% se %.1f%% days %d" % (100 * b["gross_per_dollar"], 100 * b["gross_se"], r["clusters"]))
print("\nPower projection (one-sided alpha=.05, z=1.645). sealed se ~ discovery se * sqrt(days_disc/240); shrink factors 1.0, 0.6, 0.4 of the discovery gross")
for tag, q, ex in (("K6-all gross", q_all, "resolution"), ("K6-standalone gross", q_sa, "resolution"), ("K6-all drift (exit p_a7) gross", q_all, "p_a7")):
    r = P.report(d, S(q, ex), .05); b = r["hold_to_resolution" if ex == "resolution" else "exit"]; se = b["gross_se"] * np.sqrt(r["clusters"] / 240.0)
    print(f"  {tag:34s} disc gross {100*b['gross_per_dollar']:5.1f}% se_disc {100*b['gross_se']:.1f}% -> sealed se {100*se:.1f}%  power:", {s: round(float(norm.cdf(s * b['gross_per_dollar'] / se - 1.645)), 2) for s in (1.0, 0.6, 0.4)}, f" MDE80={100*(1.645+0.842)*se:.1f}%")
