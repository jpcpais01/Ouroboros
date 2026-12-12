"""K6 parts (b) volume proxies, (c) standalone vs neg-risk and sibling count, (d) gap ~ (p_first - base rate). Discovery, end-day clusters (scheduled end)."""
from craftsman_T016_k6_common import *
d = load(); LO, HI = .35, .95
base_all = d.y.mean(); base_cls = d.groupby("cls").y.mean(); d["base"] = d.cls.map(base_cls)
print(f"base rate of YES: all {base_all:.3f}; by class", {k: round(v, 3) for k, v in base_cls.items()})
def line(tag, g, col="p_a3"):
    if len(g) < 25: print(f"  {tag:46s} n={len(g)} (too few)"); return
    r = ols([], g[col] - g.y, codes(g.end_day), []); print(f"  {tag:46s} n={len(g):5d} gap={100*r['const'][0]:+6.2f}pp se={100*r['const'][1]:.2f} t={r['const'][2]:+.1f}")
b = d[(d.p_a3 >= LO) & (d.p_a3 < HI)].copy()
print("\n(b) ex-ante activity proxies at age 3 (K6 band). NO ex-ante volume series exists in discovery (volume is a lifetime total = look-ahead).")
line("all K6 band", b)
b["moved"] = (b.p_a3 - b.p_first).abs() >= 0.02; b["stale"] = b.p_a1 == b.p_a3
line("price moved since listing (|p_a3-p_first|>=2c)", b[b.moved]); line("price not moved (<2c)", b[~b.moved])
line("p_a1 == p_a3 (stale across 2 days)", b[b.stale]); line("p_a1 != p_a3", b[~b.stale])
line("p_first == 0.5 (seed)", b[b.p_first == 0.5]); line("p_first != 0.5", b[b.p_first != 0.5])
print("  -- LOOK-AHEAD diagnostic only (lifetime volume terciles; Lemma F: volume is outcome-contaminated):")
b["vt"] = pd.qcut(b.volume, 3, labels=["low", "mid", "high"])
for t in ["low", "mid", "high"]: line(f"lifetime volume tercile {t} (>= $20k frame)", b[b.vt == t])
print("  -- lifetime volume tercile x standalone:")
for nr in (False, True):
    for t in ["low", "mid", "high"]: line(f"  neg_risk={nr} vol {t}", b[(b.vt == t) & (b.neg_risk == nr)])
print("\n(c) standalone vs neg-risk and number of sampled siblings (nsib = markets of the same event in the discovery sample)")
for age in (1, 3, 7):
    c = f"p_a{age}"; bb = d[(d[c] >= LO) & (d[c] < HI)]; print(f" age {age}:")
    line("standalone (neg_risk False)", bb[~bb.neg_risk], c); line("neg-risk legs", bb[bb.neg_risk], c)
    for lo, hi in [(1, 2), (2, 4), (4, 1000)]: line(f"neg-risk legs, sampled siblings in [{lo},{hi})", bb[bb.neg_risk & (bb.nsib >= lo) & (bb.nsib < hi)], c)
    for lo, hi in [(1, 2), (2, 4), (4, 1000)]: line(f"standalone, sampled siblings in [{lo},{hi})", bb[(~bb.neg_risk) & (bb.nsib >= lo) & (bb.nsib < hi)], c)
print("\n(d) gap = p - y regressed on (p_first - base rate), controlling price-bin FE and the move since listing (p - p_first); end-day clusters")
for age in (1, 3, 7):
    c = f"p_a{age}"; bb = d[(d[c] >= LO) & (d[c] < HI) & d.p_first.notna()].copy(); bb["gap"] = bb[c] - bb.y
    pb = pd.get_dummies(pd.cut(bb[c], [.35, .5, .65, .8, .95], right=False), drop_first=True).astype(float).values
    bb["x_all"] = bb.p_first - base_all; bb["x_cls"] = bb.p_first - bb.base; bb["move"] = bb[c] - bb.p_first; bb["seed"] = (bb.p_first == 0.5).astype(float)
    print(f" age {age}  n={len(bb)}")
    for nm, X, names in [("gap ~ (p_first-base_all)", [bb.x_all], ["pf_minus_base"]), ("gap ~ (p_first-base_cls)", [bb.x_cls], ["pf_minus_base_cls"]),
                         ("gap ~ pf-base_cls + move + priceFE", [bb.x_cls, bb.move] + list(pb.T), ["pf_minus_base_cls", "move", "b2", "b3", "b4"]),
                         ("gap ~ pf-base_cls + move + seed + priceFE", [bb.x_cls, bb.move, bb.seed] + list(pb.T), ["pf_minus_base_cls", "move", "seed", "b2", "b3", "b4"])]:
        r = ols(X, bb.gap, codes(bb.end_day), names); print("   ", f"{nm:44s}", fmt({k: v for k, v in r.items() if k in ('const', 'pf_minus_base', 'pf_minus_base_cls', 'move', 'seed')}))
    for tag, m in [("standalone", ~bb.neg_risk), ("neg-risk legs", bb.neg_risk), ("p_first != 0.5", bb.p_first != 0.5)]:
        g = bb[m]; pbg = pd.get_dummies(pd.cut(g[c], [.35, .5, .65, .8, .95], right=False), drop_first=True).astype(float).values
        r = ols([g.x_cls, g.move] + list(pbg.T), g.gap, codes(g.end_day), ["pf_minus_base_cls", "move", "b2", "b3", "b4"]); print("   ", f"within {tag:30s}", fmt({k: v for k, v in r.items() if k in ('const', 'pf_minus_base_cls', 'move')}))
print("\n(d2) is the age-3 gap explained by the category base rate of the class? gap by class at age 3 (K6 band)")
for k in P.CLASSES: line(f"class {k}", b[b.cls == k])
