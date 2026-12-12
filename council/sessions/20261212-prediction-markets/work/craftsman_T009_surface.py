"""craftsman_T009_surface: calibration surface on Polymarket DISCOVERY (ex-ante clocks p_s*, p_a*), p x lead heatmap data, logit slopes (cluster by event),
contract- vs event-weighting, lead trend / carry regressions, era split, Manifold control, null-max (look-elsewhere) simulation. Appends to the ledger
(run AFTER craftsman_T009_audit.py, which resets it).   python3 craftsman_T009_surface.py > craftsman_T009_surface.out"""
import numpy as np, pandas as pd, re
from scipy import stats
from craftsman_T009_common import *
P = load("polymarket"); P["cl"] = clusters(P)
BINS = [0, .02, .05, .10, .20, .35, .50, .65, .80, .90, .95, .98, 1.0001]
LEADS = [1, 3, 7, 14, 30]
rng = np.random.default_rng(20261212)
def cellz(g, cl, w=None):
    return cell_stats(g[0], g[1], cl, w)
# ---------------------------------------------------------------- S1 heatmap
print("== S1. p x lead heatmap: gap = freq(y) - mean(p) per price bucket; contract-weighted (c) and event-weighted (e); cluster-robust by event ==")
rows = []; cellidx = {}
for clock in ("s", "a"):
    for N in LEADS:
        col = f"p_{clock}{N}"; D = P[P[col].notna()]
        for lo, hi in zip(BINS[:-1], BINS[1:]):
            g = D[(D[col] >= lo) & (D[col] < hi)]
            if len(g) < 2: continue
            cl = pd.factorize(g.cl)[0]; w = event_weights(cl)
            mc, sc = cell_stats(g.y.values, g[col].values, cl); me, se_ = cell_stats(g.y.values, g[col].values, cl, w)
            zc, sc0 = cell_z0(g.y.values, g[col].values, cl); ze, se0_ = cell_z0(g.y.values, g[col].values, cl, w)
            ret_yes = g.y.sum() / g[col].sum() - 1 if g[col].sum() > 0 else np.nan     # per-dollar return of buying YES at the mid (no cost), ratio estimator
            rows.append(dict(clock=clock, lead=N, lo=lo, hi=hi, n=len(g), events=len(np.unique(cl)), mean_p=g[col].mean(), freq_y=g.y.mean(),
                             gap_c=mc, se_c=sc, se0_c=sc0, z_c=zc, gap_e=me, se_e=se_, se0_e=se0_, z_e=ze,
                             freq_y_event_w=np.average(g.y, weights=w), mean_p_event_w=np.average(g[col], weights=w), ret_yes_mid=ret_yes))
            for tag, mm, ss, zz in (("c", mc, sc, zc), ("e", me, se_, ze)):
                log_row(family="surface.cell", id=f"S1.{col}.[{lo},{hi}).{tag}", desc=f"gap y-p, {col}, bucket, {'contract' if tag=='c' else 'event'}-weighted", n=len(g), n_clusters=len(np.unique(cl)),
                        estimate=mm, se=ss, lo95=mm - 1.96 * ss, hi95=mm + 1.96 * ss, stat=zz, pvalue=2 * stats.norm.sf(abs(zz)), note='z from null-imposed SE; CI from recentred SE (unreliable if freq_y in {0,1})')
H = pd.DataFrame(rows); H["logit_freq"] = logit(H.freq_y.clip(1e-3, 1 - 1e-3)); H["logit_p"] = logit(H.mean_p)
H.to_csv(WORK + "/craftsman_T009_heatmap.csv", index=False)
Hs = H[H.clock == "s"]
for val, nm in (("gap_c", "contract-weighted gap (percentage points)"), ("gap_e", "event-weighted gap (percentage points)"), ("z_c", "z (contract-weighted)"), ("n", "n markets")):
    pv = Hs.pivot(index="lo", columns="lead", values=val); pv.index = ["[%.2f,%.2f)" % (a, b) for a, b in zip(pv.index, BINS[1:])]
    print("\nclock s (days before SCHEDULED end), %s" % nm); print((pv * (100 if val.startswith("gap") else 1)).round(1 if val != "n" else 0).to_string())
Ha = H[H.clock == "a"]
for val, nm in (("gap_c", "contract-weighted gap (pp)"), ("z_c", "z")):
    pv = Ha.pivot(index="lo", columns="lead", values=val); pv.index = ["[%.2f,%.2f)" % (a, b) for a, b in zip(pv.index, BINS[1:])]
    print("\nclock a (age in days), %s" % nm); print((pv * (100 if val.startswith("gap") else 1)).round(1).to_string())
print("\nwrote craftsman_T009_heatmap.csv (%d cells; all with n,events,gap,se,z, contract and event weighting)" % len(H))

# ---------------------------------------------------------------- S2 null-max
print("\n== S2. look-elsewhere: distribution of max |z| over the heatmap cells when y ~ Bernoulli(p) independently (efficient null, no clustering) ==")
def cells_for(clock):
    out = []
    for N in LEADS:
        col = f"p_{clock}{N}"; D = P[P[col].notna()]
        for lo, hi in zip(BINS[:-1], BINS[1:]):
            m = D[(D[col] >= lo) & (D[col] < hi)]
            if len(m) >= 2: out.append((m.cl.values, m[col].values))
    return out
for clock in ("s", "a"):
    cells = cells_for(clock); B = 300; mx = []
    for b in range(B):
        zs = []
        for clv, pv in cells:
            ys = (rng.random(len(pv)) < pv).astype(float); u, inv = np.unique(clv, return_inverse=True)
            zz, _ = cell_z0(ys, pv, inv); zs.append(abs(zz) if zz == zz else 0)
        mx.append(max(zs))
    mx = np.array(mx); crit = np.quantile(mx, 0.95)
    obs = H[H.clock == clock].z_c.abs()
    print("  clock %s: %d cells; null max|z|: median %.2f, 95%% quantile %.2f; observed max|z| = %.2f; #cells |z|>1.96: %d (expected by chance %.1f), |z|>%.2f: %d" % (clock, len(cells), np.median(mx), crit, obs.max(), (obs > 1.96).sum(), 0.05 * len(cells), crit, (obs > crit).sum()))
    log_row(family="surface.nullmax", id=f"S2.{clock}", desc="95% quantile of max|z| under efficient null (indep. Bernoulli)", n=len(cells), estimate=crit, stat=obs.max())
    print("     cells beyond the max-null bound:", [(r.lead, r.lo, round(r.z_c, 2), round(100 * r.gap_c, 1)) for r in H[(H.clock == clock) & (H.z_c.abs() > crit)].itertuples()])

# ---------------------------------------------------------------- S3 slopes
print("\n== S3. logistic calibration  logit P(y)=a+b*logit(p): b>1 = classic favourite-longshot bias (longshots overpriced, favourites underpriced); b<1 = REVERSE (extreme prices too extreme: favourites overpriced, longshots underpriced) ==")
print("col | n | G(events) | a [se] | b [se] | Wald p(a=0,b=1) | b event-weighted [se] | b (cluster=end-week) se | curvature c [se] | b on p in [.02,.98]")
def endweek(D): return pd.factorize((D.t_end // (7 * 86400)))[0]
slope_rows = []
for clock in ("s", "a"):
    for N in LEADS + ([60, 90, 180] if clock == "s" else [90]):
        col = f"p_{clock}{N}"; D = P[P[col].notna()]
        if len(D) < 300: continue
        cl = pd.factorize(D.cl)[0]; f = logit_calib(D.y.values, D[col].values, cl); fe = logit_calib(D.y.values, D[col].values, cl, w=event_weights(cl))
        fw = logit_calib(D.y.values, D[col].values, endweek(D)); fq = logit_calib(D.y.values, D[col].values, cl, quad=True)
        T = D[(D[col] > .02) & (D[col] < .98)]; ft = logit_calib(T.y.values, T[col].values, pd.factorize(T.cl)[0])
        print("%-6s | %5d | %5d | %+.3f [%.3f] | %.3f [%.3f] | %.1e | %.3f [%.3f] | %.3f | %+.3f [%.3f] | %.3f [%.3f]" % (col, len(D), f["G"], f["a"], f["se_a"], f["b"], f["se_b"], f["p_wald"], fe["b"], fe["se_b"], fw["se_b"], fq["c"], fq["se_c"], ft["b"], ft["se_b"]))
        slope_rows.append(dict(col=col, clock=clock, lead=N, n=len(D), G=f["G"], a=f["a"], se_a=f["se_a"], b=f["b"], se_b=f["se_b"], p_wald=f["p_wald"], b_event_w=fe["b"], se_b_event_w=fe["se_b"], se_b_endweek=fw["se_b"],
                               curv=fq["c"], se_curv=fq["se_c"], b_trim=ft["b"], se_b_trim=ft["se_b"]))
        for tag, ff, nm in (("b", f, "contract"), ("b_e", fe, "event-weighted"), ("b_trim", ft, "trimmed .02-.98")):
            log_row(family="surface.slope", id=f"S3.{col}.{tag}", desc=f"logit slope, {nm}", n=len(D), n_clusters=ff["G"], estimate=ff["b"], se=ff["se_b"], lo95=ff["b"] - 1.96 * ff["se_b"], hi95=ff["b"] + 1.96 * ff["se_b"], stat=ff["chi2"], pvalue=ff["p_wald"])
        log_row(family="surface.slope", id=f"S3.{col}.curv", desc="quadratic term in logit p (straight-line test)", n=len(D), estimate=fq["c"], se=fq["se_c"], stat=fq["c"] / fq["se_c"], pvalue=2 * stats.norm.sf(abs(fq["c"] / fq["se_c"])))
pd.DataFrame(slope_rows).to_csv(WORK + "/craftsman_T009_slopes.csv", index=False)

# ---------------------------------------------------------------- S4 lead trend & carry
print("\n== S4. lead dependence ==")
# (a) common sample (markets that have ALL of p_s1..p_s30): slope by lead
C = P.dropna(subset=[f"p_s{N}" for N in LEADS]); cl = pd.factorize(C.cl)[0]
print("(a) common sample with all p_s1..p_s30: n=%d, events=%d" % (len(C), cl.max() + 1))
for N in LEADS:
    f = logit_calib(C.y.values, C[f"p_s{N}"].values, cl); print("   p_s%-3d b=%.3f [%.3f]  a=%+.3f  mean(y-p)=%+.4f" % (N, f["b"], f["se_b"], f["a"], (C.y - C[f"p_s{N}"]).mean()))
    log_row(family="lead", id=f"S4a.p_s{N}", desc="slope on common-all-leads sample", n=len(C), n_clusters=cl.max() + 1, estimate=f["b"], se=f["se_b"], pvalue=f["p_wald"])
# (b) stacked model: logit P = a + (b0 + b1 log N) z, rows stacked across leads, cluster by event
st = []
for N in [1, 3, 7, 14, 30, 60, 90, 180]:
    col = f"p_s{N}"; D = P[P[col].notna()][["cl", "y", col]].copy(); D["p"] = D[col]; D["N"] = N; st.append(D)
St = pd.concat(st); z = logit(St.p.values); lN = np.log(St.N.values / 7.0); cl = pd.factorize(St.cl)[0]
X = np.column_stack([np.ones(len(z)), z, lN, z * lN]); beta = np.array([0, 1, 0, 0.]); y = St.y.values
for _ in range(40):
    mu = expit(X @ beta); W = mu * (1 - mu) + 1e-12; H_ = X.T @ (X * W[:, None]); step = np.linalg.solve(H_, X.T @ (y - mu)); beta += step
    if abs(step).max() < 1e-9: break
mu = expit(X @ beta); W = mu * (1 - mu) + 1e-12; Hi = np.linalg.inv(X.T @ (X * W[:, None])); cov = cluster_sandwich(X, y - mu, np.ones(len(y)), cl, Hi); se = np.sqrt(np.diag(cov))
print("(b) stacked leads 1..180 (rows repeated per market, cluster=event): logit P = a + b0 z + c log(N/7) + b1 z log(N/7)")
for nm, b_, s_ in zip(["a", "b0", "c", "b1"], beta, se):
    print("   %-3s %+.4f (se %.4f)  z=%.2f" % (nm, b_, s_, b_ / s_)); log_row(family="lead", id=f"S4b.{nm}", desc="stacked-lead logistic model coefficient", n=len(St), estimate=b_, se=s_, stat=b_ / s_, pvalue=2 * stats.norm.sf(abs(b_ / s_)))
print("   -> b1>0: the slope b grows with the lead (classic FLB strengthens with horizon, Page-Clemen); Visionary P3 predicted b -> 1 from the shrinkage side b<1 at long lead, i.e. b1<0.")
# (c) carry regression: y-p = beta*(2p-1)*N/365 (Heretic H2: beta ~ r/2 ~ 0.02) on stacked leads, and longshot-only (Intuitionist T2: (p-f)/(1-f) grows ~ r*N)
St["g"] = St.y - St.p; St["x"] = (2 * St.p - 1) * St.N / 365
def ols_cl(x, yv, cl, extra=None):
    Xc = np.column_stack([np.ones(len(x)), x]); b_ = np.linalg.solve(Xc.T @ Xc, Xc.T @ yv); r = yv - Xc @ b_; Hi = np.linalg.inv(Xc.T @ Xc)
    cov = cluster_sandwich(Xc, r, np.ones(len(x)), cl, Hi); return b_, np.sqrt(np.diag(cov))
b_, s_ = ols_cl(St.x.values, St.g.values, cl)
print("(c) H2 carry regression  y-p = a + beta*(2p-1)*N/365 : beta=%.4f (se %.4f), a=%+.4f   [carry predicts beta~r/2~0.02]" % (b_[1], s_[1], b_[0]))
log_row(family="lead", id="S4c.carry_all", desc="beta in y-p=a+beta*(2p-1)*N/365, stacked leads", n=len(St), estimate=b_[1], se=s_[1], stat=b_[1] / s_[1], pvalue=2 * stats.norm.sf(abs(b_[1] / s_[1])))
for nm, msk in (("p<0.10", St.p < .10), ("p>0.90", St.p > .90)):
    S2_ = St[msk]; c2 = pd.factorize(S2_.cl)[0]; xx = S2_.N.values / 365; b2, s2 = ols_cl(xx, S2_.g.values, c2)
    print("    %-7s y-p = a + beta*N/365 : beta=%+.4f (se %.4f), a=%+.4f (n=%d)   [carry: longshots beta<0 ~ -r*p, favourites beta>0 ~ +r*(1-p)]" % (nm, b2[1], s2[1], b2[0], len(S2_)))
    log_row(family="lead", id=f"S4c.{nm}", desc=f"slope of (y-p) on N/365, {nm}", n=len(S2_), estimate=b2[1], se=s2[1], stat=b2[1] / s2[1], pvalue=2 * stats.norm.sf(abs(b2[1] / s2[1])))

# ---------------------------------------------------------------- S5 era split
print("\n== S5. time-of-era split inside discovery (by t_start, an ex-ante date) ==")
P["era3"] = pd.qcut(P.t_start, 3, labels=["E1", "E2", "E3"]); P["era2"] = pd.qcut(P.t_start, 2, labels=["D1", "D2"])
print("era boundaries (t_start):", [str(pd.Timestamp(x, unit="s").date()) for x in P.t_start.quantile([0, 1 / 3, .5, 2 / 3, 1])])
for col in ("p_s1", "p_s3", "p_s7", "p_s14", "p_a3", "p_a7"):
    for erc in ("era2", "era3"):
        for k, g in P[P[col].notna()].groupby(erc, observed=True):
            cl = pd.factorize(g.cl)[0]; f = logit_calib(g.y.values, g[col].values, cl); lo_ = g[g[col] < .10]; hi_ = g[g[col] >= .90]
            m1, s1 = cell_stats(lo_.y.values, lo_[col].values, pd.factorize(lo_.cl)[0]); m2, s2 = cell_stats(hi_.y.values, hi_[col].values, pd.factorize(hi_.cl)[0])
            print("  %-5s %-4s %-3s n=%5d G=%4d  b=%.3f [%.3f]  a=%+.3f | gap(p<.10)=%+.4f [%.4f] n=%d | gap(p>=.90)=%+.4f [%.4f] n=%d" % (col, erc, k, len(g), f["G"], f["b"], f["se_b"], f["a"], m1, s1, len(lo_), m2, s2, len(hi_)))
            log_row(family="era", id=f"S5.{col}.{erc}.{k}.b", desc="logit slope by era", n=len(g), n_clusters=f["G"], estimate=f["b"], se=f["se_b"], pvalue=f["p_wald"])
            log_row(family="era", id=f"S5.{col}.{erc}.{k}.gap_long", desc="gap p<.10 by era", n=len(lo_), estimate=m1, se=s1)
            log_row(family="era", id=f"S5.{col}.{erc}.{k}.gap_fav", desc="gap p>=.90 by era", n=len(hi_), estimate=m2, se=s2)
# ---------------------------------------------------------------- S6 category (keyword)
def cat(q):
    ql = q.lower()
    if re.search(r"price of|bitcoin|ethereum|solana|\bxrp\b|\bbnb\b|dogecoin|btc|eth |crypto|reach \$|dip to \$", ql): return "crypto"
    if re.search(r"win on 20\d\d|vs\.|\bo/u\b|spread|nba|nfl|nhl|mlb|premier league|fc |wins the|win the .* (cup|league|title|open|bowl)|draft", ql): return "sports"
    if re.search(r"tweet|post .* times|say .*during|mention", ql): return "social/mentions"
    if re.search(r"trump|biden|election|president|senate|congress|mayor|primary|minister|ukraine|russia|israel|iran|gaza|tariff|fed |rate|cpi|jobs", ql): return "politics/macro"
    return "other"
P["kcat"] = P.question.map(cat); print("\n== S6. keyword categories (the `category` field is ~empty): counts ==")
print(P.kcat.value_counts().to_string())
print("col | cat | n | G | b [se] | a | gap(p<.10) | gap(p>=.90)")
for col in ("p_s3", "p_a7"):
    for k, g in P[P[col].notna()].groupby("kcat"):
        cl = pd.factorize(g.cl)[0]; f = logit_calib(g.y.values, g[col].values, cl); lo_ = g[g[col] < .10]; hi_ = g[g[col] >= .90]
        m1, s1 = cell_stats(lo_.y.values, lo_[col].values, pd.factorize(lo_.cl)[0]) if len(lo_) > 5 else (np.nan, np.nan); m2, s2 = cell_stats(hi_.y.values, hi_[col].values, pd.factorize(hi_.cl)[0]) if len(hi_) > 5 else (np.nan, np.nan)
        print("  %-5s %-16s n=%5d G=%4d b=%.3f [%.3f] a=%+.3f | gap(p<.10)=%+.4f [%.4f] | gap(p>=.90)=%+.4f [%.4f]" % (col, k, len(g), f["G"], f["b"], f["se_b"], f["a"], m1, s1, m2, s2))
        log_row(family="category", id=f"S6.{col}.{k}.b", desc="logit slope by keyword category", n=len(g), n_clusters=f["G"], estimate=f["b"], se=f["se_b"], pvalue=f["p_wald"])
        log_row(family="category", id=f"S6.{col}.{k}.gap_long", desc="gap p<.10", n=len(lo_), estimate=m1, se=s1); log_row(family="category", id=f"S6.{col}.{k}.gap_fav", desc="gap p>=.90", n=len(hi_), estimate=m2, se=s2)
print("\n== S7. neg-risk vs binary-standalone ==")
for col in ("p_s3", "p_a7"):
    for k, g in P[P[col].notna()].groupby("neg_risk"):
        cl = pd.factorize(g.cl)[0]; f = logit_calib(g.y.values, g[col].values, cl); print("  %-5s neg_risk=%-5s n=%5d b=%.3f [%.3f] a=%+.3f mean gap %+.4f" % (col, k, len(g), f["b"], f["se_b"], f["a"], (g.y - g[col]).mean()))
        log_row(family="negrisk", id=f"S7.{col}.{k}", desc="logit slope by neg_risk flag", n=len(g), estimate=f["b"], se=f["se_b"], pvalue=f["p_wald"])

# ---------------------------------------------------------------- S8 Manifold control
print("\n== S8. Manifold (play money) control: ONLY p_last (final probability, lead ~0), no history; Polymarket analogue is p_s1 / p_d1 ==")
M = load("manifold"); M["cl"] = clusters(M)
print("n=%d, y mean %.3f, bettors median %d, volume median %.0f (play-money mana)" % (len(M), M.y.mean(), M.bettors.median(), M.volume.median()))
def mrow(nm, g, col="p_last"):
    if len(g) < 100: return
    cl = pd.factorize(g.cl)[0]; f = logit_calib(g.y.values, g[col].values, cl)
    lo_ = g[g[col] < .10]; hi_ = g[g[col] >= .90]; m1, s1 = cell_stats(lo_.y.values, lo_[col].values, pd.factorize(lo_.cl)[0]); m2, s2 = cell_stats(hi_.y.values, hi_[col].values, pd.factorize(hi_.cl)[0])
    print("  %-34s n=%5d b=%.3f [%.3f] a=%+.3f Wald p=%.1e | gap(p<.10)=%+.4f [%.4f] | gap(p>=.90)=%+.4f [%.4f]" % (nm, len(g), f["b"], f["se_b"], f["a"], f["p_wald"], m1, s1, m2, s2))
    log_row(family="manifold", id="S8." + nm, desc="Manifold p_last logit slope", n=len(g), estimate=f["b"], se=f["se_b"], lo95=f["b"] - 1.96 * f["se_b"], hi95=f["b"] + 1.96 * f["se_b"], pvalue=f["p_wald"])
    log_row(family="manifold", id="S8.gl." + nm, desc="gap p<.10", n=len(lo_), estimate=m1, se=s1); log_row(family="manifold", id="S8.gh." + nm, desc="gap p>=.90", n=len(hi_), estimate=m2, se=s2)
mrow("all", M); mrow("bettors>=10", M[M.bettors >= 10]); mrow("bettors>=25", M[M.bettors >= 25]); mrow("bettors>=50", M[M.bettors >= 50]); mrow("volume>=1000 mana", M[M.volume >= 1000])
M["lq"] = pd.qcut(M.life_days, 3, labels=["short", "mid", "long"])
for k, g in M[M.bettors >= 10].groupby("lq", observed=True): mrow(f"bettors>=10, life tercile {k} (look-ahead!)", g)
M["era3"] = pd.qcut(M.t_start, 3, labels=["E1", "E2", "E3"])
for k, g in M[M.bettors >= 10].groupby("era3", observed=True): mrow(f"bettors>=10, era {k}", g)
print("  Polymarket analogue at lead ~0: ", end="")
for col in ("p_s1", "p_d1"):
    g = P[P[col].notna()]; f = logit_calib(g.y.values, g[col].values, pd.factorize(g.cl)[0]); print("%s n=%d b=%.3f [%.3f]; " % (col, len(g), f["b"], f["se_b"]), end="")
print("\n  Manifold bucket table (bettors>=10): bucket n mean_p freq_y gap(se)")
g0 = M[M.bettors >= 10]
for lo, hi in zip(BINS[:-1], BINS[1:]):
    g = g0[(g0.p_last >= lo) & (g0.p_last < hi)]
    if len(g) > 5:
        m, s = cell_stats(g.y.values, g.p_last.values, pd.factorize(g.cl)[0]); print("   [%.2f,%.2f) %5d  %.3f  %.3f  %+.3f (%.3f)" % (lo, hi, len(g), g.p_last.mean(), g.y.mean(), m, s)); log_row(family="manifold", id=f"S8.cell.[{lo},{hi})", desc="gap, bettors>=10", n=len(g), estimate=m, se=s)

# ---------------------------------------------------------------- S9 initial-price artefact and Cardozo-type weighting
print("\n== S9a. stale initial prices: share of p_a{N} exactly equal to the listing value and gap there ==")
for N in (1, 3, 7, 14):
    col = f"p_a{N}"; D = P[P[col].notna()]; m5 = (D[col] == 0.5); mm, se = cell_stats(D.y[m5].values, D[col][m5].values, pd.factorize(D.cl[m5])[0]) if m5.sum() > 5 else (np.nan, np.nan)
    D2 = D[~m5]; f = logit_calib(D2.y.values, D2[col].values, pd.factorize(D2.cl)[0])
    print("  %-5s share exactly 0.5: %.3f (n=%d) gap there %+.3f (se %.3f); slope b without them %.3f [%.3f], a %+.3f" % (col, m5.mean(), m5.sum(), mm, se, f["b"], f["se_b"], f["a"]))
    log_row(family="artefact", id=f"S9a.{col}", desc="gap at p==0.5 exactly (stale listing price)", n=int(m5.sum()), estimate=mm, se=se); log_row(family="artefact", id=f"S9a.{col}.b", desc="slope b excluding p==0.5", n=len(D2), estimate=f["b"], se=f["se_b"], pvalue=f["p_wald"])
print("\n== S9b. contract- vs event-weighted per-dollar return of buying YES at the mid (NO cost), by band; ratio estimator, 95%% cluster-bootstrap by event (Cardozo-Rivero-Wildemauwe sign test) ==")
print("clock/lead | band | n | events | contract-w return [CI] | event-w return [CI]")
for clock in ("s", "a"):
    for N in LEADS:
        col = f"p_{clock}{N}"; D = P[P[col].notna()]
        for lo, hi in [(0, .05), (.05, .10), (.10, .20), (.90, .98)]:
            g = D[(D[col] >= lo) & (D[col] < hi)]
            if len(g) < 30: continue
            cl = pd.factorize(g.cl)[0]; w = event_weights(cl)
            rc = boot_ratio(g.y.values.astype(float), g[col].values, cl); re_ = boot_ratio(g.y.values * w, g[col].values * w, cl)
            print("  %s%-3d [%.2f,%.2f) n=%5d G=%4d | %+.3f [%+.3f,%+.3f] | %+.3f [%+.3f,%+.3f]" % (clock, N, lo, hi, len(g), cl.max() + 1, rc[0] - 1, rc[1] - 1, rc[2] - 1, re_[0] - 1, re_[1] - 1, re_[2] - 1))
            for tag, rr in (("c", rc), ("e", re_)): log_row(family="weighting", id=f"S9b.{col}.[{lo},{hi}).{tag}", desc="per-dollar YES return at mid", n=len(g), n_clusters=cl.max() + 1, estimate=rr[0] - 1, lo95=rr[1] - 1, hi95=rr[2] - 1)

# ---------------------------------------------------------------- S10 silver holdout of a learned calibration map (D1 -> D2, split by t_start median)
print("\n== S10. learned calibration map, silver holdout inside discovery: fit on D1 (t_start < median), score on D2; log-loss and Brier gain over the raw price ==")
print("map = logit P = a + b*logit p fitted per lead column on D1 ('per-lead'), or pooled stacked a+b0 z + c log(N/7) + b1 z log(N/7) ('pooled'); gain>0 = map beats price; CI cluster bootstrap by event on D2")
med = P.t_start.median(); D1m = P.t_start < med
def ll(y, q): q = np.clip(q, 1e-4, 1 - 1e-4); return -(y * np.log(q) + (1 - y) * np.log(1 - q))
for col in ("p_s1", "p_s3", "p_s7", "p_s14", "p_s30", "p_a3", "p_a7", "p_a14", "p_a30"):
    A = P[P[col].notna() & D1m]; B_ = P[P[col].notna() & ~D1m]
    if len(A) < 300 or len(B_) < 300: continue
    f = logit_calib(A.y.values, A[col].values, pd.factorize(A.cl)[0]); q = expit(f["a"] + f["b"] * logit(B_[col].values)); pr = np.clip(B_[col].values, 1e-4, 1 - 1e-4)
    dll = ll(B_.y.values, pr) - ll(B_.y.values, q); dbr = (B_.y.values - pr) ** 2 - (B_.y.values - q) ** 2; cl = pd.factorize(B_.cl)[0]
    r1 = boot_ratio(dll, np.ones(len(dll)), cl); r2 = boot_ratio(dbr, np.ones(len(dll)), cl)
    print("  %-5s fit D1 n=%5d (a=%+.3f b=%.3f) -> D2 n=%5d: logloss gain %+.5f [%+.5f,%+.5f]   Brier gain %+.5f [%+.5f,%+.5f]" % (col, len(A), f["a"], f["b"], len(B_), r1[0], r1[1], r1[2], r2[0], r2[1], r2[2]))
    log_row(family="map", id=f"S10.{col}.ll", desc="D1->D2 logloss gain of per-lead logistic map vs raw price", n=len(B_), estimate=r1[0], lo95=r1[1], hi95=r1[2]); log_row(family="map", id=f"S10.{col}.brier", desc="D1->D2 Brier gain", n=len(B_), estimate=r2[0], lo95=r2[1], hi95=r2[2])
# pooled stacked map
def stack(Dm, clock="s", leads=(1, 3, 7, 14, 30, 60, 90, 180)):
    out = []
    for N in leads:
        col = f"p_{clock}{N}"
        if col not in P: continue
        T = P[P[col].notna() & Dm][["cl", "y", col]].copy(); T["p"] = T[col]; T["N"] = N; out.append(T)
    return pd.concat(out)
for clock in ("s", "a"):
    leads = (1, 3, 7, 14, 30, 60, 90, 180) if clock == "s" else (1, 3, 7, 14, 30, 90)
    A = stack(D1m, clock, leads); B_ = stack(~D1m, clock, leads)
    def feats(T): z = logit(T.p.values); l = np.log(T.N.values / 7.0); return np.column_stack([np.ones(len(z)), z, l, z * l])
    X = feats(A); beta = np.array([0, 1, 0, 0.]); yv = A.y.values
    for _ in range(40):
        mu = expit(X @ beta); W = mu * (1 - mu) + 1e-12; step = np.linalg.solve(X.T @ (X * W[:, None]), X.T @ (yv - mu)); beta += step
        if abs(step).max() < 1e-9: break
    q = expit(feats(B_) @ beta); pr = np.clip(B_.p.values, 1e-4, 1 - 1e-4); dll = ll(B_.y.values, pr) - ll(B_.y.values, q); dbr = (B_.y.values - pr) ** 2 - (B_.y.values - q) ** 2; cl = pd.factorize(B_.cl)[0]
    r1 = boot_ratio(dll, np.ones(len(dll)), cl); r2 = boot_ratio(dbr, np.ones(len(dll)), cl)
    print("  pooled-%s fit D1 (a,b0,c,b1)=%s -> D2 rows=%d: logloss gain %+.5f [%+.5f,%+.5f]  Brier gain %+.5f [%+.5f,%+.5f]" % (clock, np.round(beta, 3), len(B_), r1[0], r1[1], r1[2], r2[0], r2[1], r2[2]))
    log_row(family="map", id=f"S10.pooled_{clock}.ll", desc="D1->D2 logloss gain pooled map", n=len(B_), estimate=r1[0], lo95=r1[1], hi95=r1[2]); log_row(family="map", id=f"S10.pooled_{clock}.brier", desc="D1->D2 Brier gain", n=len(B_), estimate=r2[0], lo95=r2[1], hi95=r2[2])
