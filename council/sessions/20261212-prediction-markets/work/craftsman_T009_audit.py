"""craftsman_T009_audit: CLOCK / LEAK AUDIT on Polymarket discovery.  Look-ahead columns (p_d*, life_days, volume, t_end, early_close, p_last)
versus ex-ante ones (p_s*, p_a*, end_sched, life_sched_days).   python3 craftsman_T009_audit.py > craftsman_T009_audit.out"""
import numpy as np, pandas as pd
from craftsman_T009_common import *
reset_ledger()
P = load("polymarket"); cut = 1771545600
P["cl"] = clusters(P); P["late_d"] = (P.t_end - P.end_sched) / 86400
print("N markets", len(P), "events", P.cl.nunique(), "y mean %.4f" % P.y.mean())
print("\n== A0. basic leak facts ==")
print("p_last == y exactly: %.4f of markets (p_last is the settlement price, pure outcome)" % (P.p_last == P.y).mean())
print("early_close (last obs > 1d before scheduled end): %.3f ; P(y=1|early)=%.3f vs on-time-or-late %.3f" % (P.early_close.mean(), P.y[P.early_close].mean(), P.y[~P.early_close].mean()))
for lo, hi in [(-1e9, -7), (-7, -1), (-1, 1), (1, 7), (7, 30), (30, 1e9)]:
    m = (P.late_d >= lo) & (P.late_d < hi); print("  t_end - end_sched in [%g,%g) days: n=%5d (%.1f%%)  P(y=1)=%.3f" % (lo, hi, m.sum(), 100 * m.mean(), P.y[m].mean()))
print("life_sched_days <=0: %d markets ; life_sched_days vs life_days corr %.3f" % ((P.life_sched_days <= 0).sum(), P[["life_sched_days", "life_days"]].corr().iloc[0, 1]))
# split leak: discovery membership is decided by REALISED t_end
m = P.end_sched >= cut
print("discovery markets whose SCHEDULED end is on/after the cutoff (they closed early, so they are here): n=%d, P(y=1)=%.3f vs %.3f for the rest" % (m.sum(), P.y[m].mean(), P.y[~m].mean()))
log_row(family="audit", id="A0.splitleak", desc="n discovery mkts with end_sched>=cutoff", n=int(m.sum()), estimate=P.y[m].mean())

print("\n== A1. outcome predicted by look-ahead-only variables (AUC of y) ==")
from scipy.stats import rankdata
def auc(x, y):
    ok = ~np.isnan(x); x, y = x[ok], y[ok]; r = rankdata(x); n1 = y.sum(); n0 = len(y) - n1
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)
for c in ["p_last", "life_days", "life_sched_days", "volume", "n_obs", "early_close", "late_d"]:
    a = auc(P[c].astype(float).values, P.y.values); print("  AUC(y ~ %-16s) = %.3f" % (c, a)); log_row(family="audit", id="A1.auc." + c, desc="AUC of column for y", n=len(P), estimate=a)
for c in ["p_d7", "p_s7", "p_a7", "p_s1", "p_d1", "p_a1"]:
    a = auc(P[c].values, P.y.values); print("  AUC(y ~ %-16s) = %.3f   (n=%d)" % (c, a, P[c].notna().sum()))
print("  (life_days is end-minus-start of the REALISED history: AUC far from 0.5 means the clock itself carries the outcome)")
# volume trap: calibration by lifetime volume tercile of an ex-ante price
print("\n== A2. volume trap: mean(y) - mean(p_a7) by LIFETIME volume tercile (volume is a post-outcome total) ==")
S = P[P.p_a7.notna()].copy(); S["vq"] = pd.qcut(S.volume, 3, labels=["low", "mid", "high"])
for q, g in S.groupby("vq", observed=True):
    mm, se = cell_stats(g.y.values, g.p_a7.values, clusters(g)); print("  vol %-4s n=%5d  mean p_a7=%.3f  freq y=%.3f  gap=%+.3f (se %.3f)" % (q, len(g), g.p_a7.mean(), g.y.mean(), mm, se))
    log_row(family="audit", id="A2.vol." + q, desc="gap y-p_a7 by lifetime volume tercile", n=len(g), estimate=mm, se=se)
for lo, hi in [(0.02, 0.10), (0.10, 0.30)]:
    for q, g in S[(S.p_a7 >= lo) & (S.p_a7 < hi)].groupby("vq", observed=True):
        mm, se = cell_stats(g.y.values, g.p_a7.values, clusters(g)); print("     p_a7 in [%.2f,%.2f) vol %-4s n=%5d  freq y=%.3f vs p=%.3f gap=%+.3f (se %.3f)" % (lo, hi, q, len(g), g.y.mean(), g.p_a7.mean(), mm, se))
        log_row(family="audit", id=f"A2.vol.{lo}-{hi}.{q}", desc="gap y-p_a7 in price band by lifetime volume tercile", n=len(g), estimate=mm, se=se)

print("\n== A3. look-ahead (p_dN, realised end) vs ex-ante (p_sN, scheduled end) at the SAME markets ==")
print("lead | n(common) | mean y | mean p_d | mean p_s | gap_d  gap_s | logit-slope b_d [CI] | b_s [CI] | Wald p(a=0,b=1) d / s")
rows = []
for N in [1, 2, 3, 7, 14, 30]:
    C = P[P[f"p_d{N}"].notna() & P[f"p_s{N}"].notna()]
    out = {}
    for tag, col in (("d", f"p_d{N}"), ("s", f"p_s{N}")):
        f = logit_calib(C.y.values, C[col].values, C.cl.values); out[tag] = f
        gm, gse = cell_stats(C.y.values, C[col].values, C.cl.values); out[tag + "gap"] = (gm, gse)
        log_row(family="audit", id=f"A3.{tag}{N}.slope", desc=f"logit slope b, {col}, common sample", n=len(C), n_clusters=f["G"], estimate=f["b"], se=f["se_b"], lo95=f["b"] - 1.96 * f["se_b"], hi95=f["b"] + 1.96 * f["se_b"], stat=f["chi2"], pvalue=f["p_wald"])
        log_row(family="audit", id=f"A3.{tag}{N}.gap", desc=f"mean(y-p), {col}, common sample", n=len(C), estimate=gm, se=gse)
    d, s = out["d"], out["s"]
    print("%3d | %5d | %.3f | %.3f | %.3f | %+.3f %+.3f | %.2f [%.2f,%.2f] | %.2f [%.2f,%.2f] | %.1e / %.1e" % (N, len(C), C.y.mean(), C[f"p_d{N}"].mean(), C[f"p_s{N}"].mean(), out["dgap"][0], out["sgap"][0],
          d["b"], d["b"] - 1.96 * d["se_b"], d["b"] + 1.96 * d["se_b"], s["b"], s["b"] - 1.96 * s["se_b"], s["b"] + 1.96 * s["se_b"], d["p_wald"], s["p_wald"]))
print("\n  calibration by price bucket at lead 7d, the same 'common' markets (freq y by bucket; look-ahead d vs ex-ante s):")
C = P[P.p_d7.notna() & P.p_s7.notna()]; bins = [0, .05, .1, .2, .3, .5, .7, .9, 1.0001]
print("   bucket      |  d: n   mean p  freq y  gap   |  s: n   mean p  freq y  gap")
for lo, hi in zip(bins[:-1], bins[1:]):
    r = "   [%.2f,%.2f) |" % (lo, hi)
    for col in ("p_d7", "p_s7"):
        g = C[(C[col] >= lo) & (C[col] < hi)]; mm, se = cell_stats(g.y.values, g[col].values, clusters(g)) if len(g) > 1 else (np.nan, np.nan)
        r += "  %5d  %.3f  %.3f  %+.3f(%.3f) |" % (len(g), g[col].mean(), g.y.mean(), mm, se)
        log_row(family="audit", id=f"A3b.{col}.{lo}", desc=f"gap y-p in bucket [{lo},{hi}) {col}, common sample", n=len(g), estimate=mm, se=se)
    print(r)
print("\n== A4. decomposition of the look-ahead artefact by realised-vs-scheduled class (p_d7 vs p_s7, markets having both) ==")
C = C.copy(); C["cls"] = np.where(C.early_close, "early_close", np.where(C.late_d > 1, "late(>1d past sched)", "on_time"))
for k, g in C.groupby("cls"):
    for col in ("p_d7", "p_s7"):
        mm, se = cell_stats(g.y.values, g[col].values, clusters(g)); print("   %-22s %-5s n=%5d  mean p=%.3f freq y=%.3f gap=%+.3f (se %.3f)" % (k, col, len(g), g[col].mean(), g.y.mean(), mm, se))
        log_row(family="audit", id=f"A4.{k}.{col}", desc="gap by class", n=len(g), estimate=mm, se=se)
print("   (NB: classes are themselves look-ahead partitions, so a gap inside early_close is expected even for ex-ante p_s; the point is the SIZE contrast p_d vs p_s on the same markets and the aggregate.)")
print("\n== A5. what is ex-ante but still selected? availability of p_sN / p_aN and the min-life filter (README: life>=3d, >=3 obs) ==")
for col in ["p_s1", "p_s3", "p_s7", "p_s30", "p_a1", "p_a7", "p_a30"]:
    a = P[col].notna(); print("   %-6s available for %5d markets; P(y)=%.3f among available vs %.3f among NaN  " % (col, a.sum(), P.y[a].mean(), P.y[~a].mean()))
print("   life_days<=3 share %.3f ; among markets with scheduled life>=7d and realised life<14 (ended early by >=? days)..." % (P.life_days <= 3).mean())
m = (P.life_sched_days >= 7) & (P.life_days < P.life_sched_days - 3)
print("   scheduled life>=7d but ended >3d early: n=%d P(y=1)=%.3f  -> those with realised life <3d are DROPPED by the build: p_a1/p_a3 over-represents NO (see T009 text)" % (m.sum(), P.y[m].mean()))
a1 = P.p_a1.dropna().index; mm, se = cell_stats(P.loc[a1, "y"].values, P.loc[a1, "p_a1"].values, P.loc[a1, "cl"].values)
print("   p_a1 gap y-p over all: %+.4f (se %.4f);  p_a14 (alive>=14d): " % (mm, se), end="")
a = P.p_a14.notna(); mm, se = cell_stats(P.y[a].values, P.p_a14[a].values, P.cl[a].values); print("%+.4f (se %.4f)" % (mm, se))

print("\n== A6. sharpness reveals the clock: Brier, log loss, AUC of d vs s on the SAME markets (calibration tables cannot see look-ahead; sharpness can) ==")
print("lead | n | Brier d / s | logloss d / s | AUC d / s | corr(p_d,p_s)")
for N in [1, 2, 3, 7, 14, 30]:
    C = P[P[f"p_d{N}"].notna() & P[f"p_s{N}"].notna()]; r = []
    for col in (f"p_d{N}", f"p_s{N}"):
        pp = np.clip(C[col].values, EPS, 1 - EPS); br = np.mean((C.y.values - pp) ** 2); ll = -np.mean(C.y.values * np.log(pp) + (1 - C.y.values) * np.log(1 - pp)); r.append((br, ll, auc(C[col].values, C.y.values)))
        log_row(family="audit", id=f"A6.{col}", desc="brier/logloss/auc common sample", n=len(C), estimate=br, stat=ll, note="auc=%.4f" % r[-1][2])
    print("%3d | %5d | %.4f / %.4f | %.4f / %.4f | %.3f / %.3f | %.3f" % (N, len(C), r[0][0], r[1][0], r[0][1], r[1][1], r[0][2], r[1][2], np.corrcoef(C[f"p_d{N}"], C[f"p_s{N}"])[0, 1]))
