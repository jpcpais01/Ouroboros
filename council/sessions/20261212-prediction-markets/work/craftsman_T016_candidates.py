"""candidate rules for pre-registration + negative controls (discovery only). Every row printed here is a cell looked at (counted in the multiplicity ledger)."""
import sys; sys.path.insert(0, "/home/user/Ouroboros/tools"); import pm_holdout as P, pandas as pd, numpy as np
d = pd.read_csv("/home/user/pmdata/discovery/polymarket.csv.gz", low_memory=False)
def S(col, q, ex="resolution", side="no", hs=0.02):
    return dict(name="x", hypothesis="x", venue="polymarket", price_col=col, query=q, side=side, half_spread=hs, exit=ex, cluster="end_day", alpha=0.05, tested={"mode": "exit" if ex != "resolution" else "resolution", "quantity": "gross"}, report_spreads=[0.02, 0.04])
cells = []
def go(tag, s):
    r = P.report(d, s, .05); b = r.get("exit" if s["exit"] != "resolution" else "hold_to_resolution")
    if b is None: print(tag, "n<2"); return
    row = dict(tag=tag, n=r["n"], days=r["clusters"], gross=round(100 * b["gross_per_dollar"], 1), t=round(b["gross_t"], 1), net2=round(100 * b["net_at_half_spread"]["0.02"]["net"], 1), net4=round(100 * b["net_at_half_spread"]["0.04"]["net"], 1),
               be=round(100 * b["breakeven_half_spread"], 1), h1=round(100 * b["first_half_net"], 1), h2=round(100 * b["second_half_net"], 1), top5=round(100 * b["top5_cluster_abs_share"]), lock=round(b["mean_lockup_days"], 1))
    cells.append(row); print(row)
print("--- negative-control candidates (expected near 0): K6 band at old age")
for lo in (16, 30, 45):
    go(f"NO band p_s3 in[.35,.95) age>={lo-3}", S("p_s3", f"p_s3 >= .35 and p_s3 < .95 and life_sched_days >= {lo+3}"))
    go(f"NO band p_s7 in[.35,.95) age>={lo-7}", S("p_s7", f"p_s7 >= .35 and p_s7 < .95 and life_sched_days >= {lo+7}"))
go("NO band p_a30 in[.35,.95)", S("p_a30", "p_a30 >= .35 and p_a30 < .95")); go("NO band p_a14 in[.35,.95)", S("p_a14", "p_a14 >= .35 and p_a14 < .95"))
print("--- standalone vs legs at older ages (the 'persistent premium')")
for nr in ("False", "True"):
    for lo in (10, 19, 33):
        go(f"neg_risk={nr} p_s3 [.35,.95) life_sched>={lo}", S("p_s3", f"p_s3 >= .35 and p_s3 < .95 and neg_risk == {nr} and life_sched_days >= {lo}"))
        go(f"neg_risk={nr} p_s7 [.35,.95) life_sched>={lo+4}", S("p_s7", f"p_s7 >= .35 and p_s7 < .95 and neg_risk == {nr} and life_sched_days >= {lo+4}"))
print("--- standalone K6 variants")
go("standalone p_a3 [.35,.95)", S("p_a3", "p_a3 >= .35 and p_a3 < .95 and neg_risk == False"))
go("standalone p_a3 [.5,.95)", S("p_a3", "p_a3 >= .5 and p_a3 < .95 and neg_risk == False"))
go("standalone p_a3 [.2,.95)", S("p_a3", "p_a3 >= .2 and p_a3 < .95 and neg_risk == False"))
go("all p_a3 [.2,.95)", S("p_a3", "p_a3 >= .2 and p_a3 < .95")); go("all p_a3 [.5,.95)", S("p_a3", "p_a3 >= .5 and p_a3 < .95"))
print("--- longshot bound (S3-type) and favourite")
go("NO p_s7 < .05 life_sched>14 (S3)", S("p_s7", "p_s7 < .05 and life_sched_days > 14", hs=0.01))
go("YES p_s1 [.9,.99) (S5)", S("p_s1", "p_s1 >= .9 and p_s1 < .99", side="yes", hs=0.005))
pd.DataFrame(cells).to_csv("craftsman_T016_candidates.csv", index=False); print(len(cells), "cells")
