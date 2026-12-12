"""K6 part (a): gap p-y in the K6 band [.35,.95) by AGE, stacking all clocks; regression with age and scheduled lead; same-market panel. end-day clusters (scheduled end)."""
from craftsman_T016_k6_common import *
d = load(); LO, HI = .35, .95
rows = []
for N in (1, 3, 7, 14, 30, 90):
    c = f"p_a{N}"; x = d[d[c].notna() & (d[c] >= LO) & (d[c] < HI)]
    rows.append(pd.DataFrame(dict(id=x.id, cl=x.end_day, p=x[c], y=x.y, age=float(N), lead=x.life_sched_days - N, fam="a", nr=x.neg_risk.astype(int), t_end=x.t_end, ls=x.life_sched_days)))
for N in (1, 2, 3, 7, 14, 30, 60, 90, 180):
    c = f"p_s{N}"; x = d[d[c].notna() & (d[c] >= LO) & (d[c] < HI)]; age = x.life_sched_days - N
    rows.append(pd.DataFrame(dict(id=x.id, cl=x.end_day, p=x[c], y=x.y, age=age, lead=float(N), fam="s", nr=x.neg_risk.astype(int), t_end=x.t_end, ls=x.life_sched_days)))
S = pd.concat(rows); S = S[S.age >= 0.5]; S["gap"] = S.p - S.y; S["cl"] = codes(S.cl)
print("stacked rows", len(S), "markets", S.id.nunique())
bins = [0.5, 2, 4, 8, 16, 32, 64, 1e9]; S["ab"] = pd.cut(S.age, bins, right=False)
print("\n(1) gap (pp, + = YES over-priced) by age bin, K6 price band, all clocks stacked; end-day-cluster se")
for b, g in S.groupby("ab", observed=True):
    r = ols([], g.gap, codes(g.cl), []); print(f"  age {str(b):>12}: n={len(g):6d} gap={100*r['const'][0]:+6.2f}pp se={100*r['const'][1]:.2f} t={r['const'][2]:+.1f}")
print("\n(2) regression gap ~ ln(1+age) [+ ln(1+lead)] [+ price-bin FE] [+ neg_risk]; cluster end-day")
S["la"] = np.log1p(S.age); S["ll"] = np.log1p(S.lead.clip(lower=0)); pb = pd.get_dummies(pd.cut(S.p, [.35, .5, .65, .8, .95], right=False), drop_first=True).astype(float).values
cl = S.cl.values
for nm, X, names in [("age only", [S.la], ["ln_age"]), ("age + lead", [S.la, S.ll], ["ln_age", "ln_lead"]), ("age+lead+priceFE", [S.la, S.ll] + list(pb.T), ["ln_age", "ln_lead", "b2", "b3", "b4"]),
                     ("age+lead+priceFE+neg_risk", [S.la, S.ll, S.nr] + list(pb.T), ["ln_age", "ln_lead", "neg_risk", "b2", "b3", "b4"])]:
    print(f"  {nm:28s}", fmt(ols(X, S.gap, cl, names)))
for tag, m in [("standalone", S.nr == 0), ("neg-risk legs", S.nr == 1)]:
    g = S[m]; pbg = pd.get_dummies(pd.cut(g.p, [.35, .5, .65, .8, .95], right=False), drop_first=True).astype(float).values
    print(f"  {tag:28s}", fmt(ols([g.la, g.ll] + list(pbg.T), g.gap, codes(g.cl), ["ln_age", "ln_lead", "b2", "b3", "b4"])))
print("\n(3) same-market panel: markets alive at age 14 (p_a1, p_a3, p_a7, p_a14 all observed), each column restricted to the K6 band on its own price")
pn = d[d.p_a14.notna() & d.p_a7.notna()]
print("  panel markets", len(pn))
for N in (1, 3, 7, 14):
    c = f"p_a{N}"; g = pn[(pn[c] >= LO) & (pn[c] < HI)]; r = ols([], g[c] - g.y, codes(g.end_day), [])
    print(f"  p_a{N:<3d} n={len(g):5d} gap={100*r['const'][0]:+6.2f}pp se={100*r['const'][1]:.2f} t={r['const'][2]:+.1f}")
print("  ... same, markets alive at age 7 only (p_a1,p_a3,p_a7 observed)")
pn = d[d.p_a7.notna()]
for N in (1, 3, 7):
    c = f"p_a{N}"; g = pn[(pn[c] >= LO) & (pn[c] < HI)]; r = ols([], g[c] - g.y, codes(g.end_day), [])
    print(f"  p_a{N:<3d} n={len(g):5d} gap={100*r['const'][0]:+6.2f}pp se={100*r['const'][1]:.2f} t={r['const'][2]:+.1f}")
print("\n(4) fixed price p_a3 band, split by the market's scheduled lifetime (scheduled lead at age 3 = life_sched-3): age is the same (3 d), lead varies")
g0 = d[(d.p_a3 >= LO) & (d.p_a3 < HI)].copy(); g0["lead"] = g0.life_sched_days - 3
for lo, hi in [(0, 4), (4, 7), (7, 14), (14, 30), (30, 90), (90, 1e5)]:
    g = g0[(g0.lead >= lo) & (g0.lead < hi)]
    if len(g) > 30: r = ols([], g.p_a3 - g.y, codes(g.end_day), []); print(f"  sched lead [{lo:>4},{hi:>6}): n={len(g):5d} gap={100*r['const'][0]:+6.2f}pp se={100*r['const'][1]:.2f} t={r['const'][2]:+.1f}")
