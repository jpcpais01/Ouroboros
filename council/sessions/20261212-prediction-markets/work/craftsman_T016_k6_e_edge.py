"""K6 part (e): gross and net edge at 1c/2c/4c half-spreads, end-day (scheduled) clustering, both exits, fee none vs conservative schedule applied to EVERY market (the sealed fee-era case). Uses tools/pm_holdout.py report()."""
import sys, json; sys.path.insert(0, "/home/user/Ouroboros/tools"); import pm_holdout as P, pandas as pd, numpy as np
d = pd.read_csv("/home/user/pmdata/discovery/polymarket.csv.gz", low_memory=False)
NOFEE = {"mode": "flat", "rate": 0.0}; FEE = {"mode": "schedule", "preset": "conservative", "active": "always"}
def spec(col, ex, q, fee, side="no"):
    return dict(name="x", hypothesis="x", venue="polymarket", price_col=col, query=q, side=side, half_spread=0.01, fee=fee, exit=ex, cluster="end_day", alpha=0.05, report_spreads=[0.01, 0.02, 0.04],
                tested={"mode": "exit" if ex != "resolution" else "resolution", "quantity": "gross"})
rows = []
def go(tag, col, ex, q, fee, feetag):
    s = spec(col, ex, q, fee); assert not (P.check_schema(s) + P.gate(s)), P.gate(s)
    r = P.report(d, s, 0.05)
    for mode, key in (("resolution", "hold_to_resolution"), ("exit " + ex, "exit")):
        if key not in r: continue
        b = r[key]; na = b["net_at_half_spread"]
        rows.append(dict(rule=tag, fee=feetag, mode=mode, n=r["n"], days=r["clusters"], neff=round(r["n_eff_by_cluster"]), gross=b["gross_per_dollar"], gross_t=b["gross_t"], gross_p=b["gross_p_signflip_one_sided"],
                         net1=na["0.01"]["net"], net2=na["0.02"]["net"], net4=na["0.04"]["net"], se1=na["0.01"]["se"], t1=na["0.01"]["net"] / na["0.01"]["se"], se4=na["0.04"]["se"], t4=na["0.04"]["net"] / na["0.04"]["se"], breakeven=b["breakeven_half_spread"],
                         be_lo=b["breakeven_half_spread_lower_at_alpha"], ann_cd=b["capital_day_annualised"], lock=b["mean_lockup_days"], top5=b["top5_cluster_abs_share"], h1=b["first_half_net"], h2=b["second_half_net"]))
band = lambda c: f"{c} >= 0.35 and {c} < 0.95"
for fee, ft in ((NOFEE, "none"), (FEE, "cons.sched ALL")):
    go("K6 age3 band", "p_a3", "p_a7", band("p_a3"), fee, ft); go("K6 age3 band", "p_a3", "resolution", band("p_a3"), fee, ft)
    go("K6 age1 band", "p_a1", "p_a3", band("p_a1"), fee, ft); go("K6 age7 band", "p_a7", "p_a14", band("p_a7"), fee, ft)
    go("K6 age1 hold", "p_a1", "resolution", band("p_a1"), fee, ft); go("K6 age7 hold", "p_a7", "resolution", band("p_a7"), fee, ft)
    go("K6 age3 STANDALONE", "p_a3", "p_a7", band("p_a3") + " and neg_risk == False", fee, ft); go("K6 age3 STANDALONE", "p_a3", "resolution", band("p_a3") + " and neg_risk == False", fee, ft)
    go("K6 age3 NEG-RISK", "p_a3", "p_a7", band("p_a3") + " and neg_risk == True", fee, ft); go("K6 age3 NEG-RISK", "p_a3", "resolution", band("p_a3") + " and neg_risk == True", fee, ft)
    go("control: p_s3, age>=30", "p_s3", "resolution", "p_s3 >= 0.35 and p_s3 < 0.95 and life_sched_days >= 33", fee, ft)
R = pd.DataFrame(rows); pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
R.to_csv("craftsman_T016_k6_e_edge.csv", index=False)
f = R.copy()
for c in ["gross", "net1", "net2", "net4", "se1", "se4", "breakeven", "be_lo", "h1", "h2", "top5"]: f[c] = (100 * f[c]).round(1)
for c in ["gross_t", "t1", "t4", "lock", "ann_cd"]: f[c] = f[c].round(1)
f["gross_p"] = f.gross_p.map(lambda x: f"{x:.4f}")
print(f.drop(columns=["se1", "se4"]).to_string(index=False))
