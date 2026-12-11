"""CRAFTSMAN T013: twin law on the Sofia catalogues.  Tight doublets = two distinct orbits of the same class 8^k whose T*
agree to 1e-9 (relative).  For each, compare the index nearest +2 of the two partners: delta = index - 2."""
import numpy as np, json, os, sys, collections
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_census_analysis as A
for cat in ('sat', 'chor'):
    rows, errs = A.load(cat)
    g = collections.defaultdict(list)
    for o in rows: g[(o['k'], '%.14e' % o['Ts_cat'])].append(o)
    dist = [v[0] for v in g.values()]
    byk = collections.defaultdict(list)
    for o in dist: byk[o['k']].append(o)
    two = []
    for k, L in byk.items():
        L.sort(key=lambda o: o['Ts_cat']); cur = [L[0]]; mult = []
        for o in L[1:]:
            if o['Ts_cat']/cur[-1]['Ts_cat']-1 < 1e-9: cur.append(o)
            else: mult.append(cur); cur = [o]
        mult.append(cur); two += [v for v in mult if len(v) == 2]
    ratios = []; other = []; nEE = collections.Counter()
    for v in two:
        d = []
        for o in v:
            a = complex(*o['a']); b = complex(*o['b'])
            if abs(a.imag) > 1e-9: d.append(None); continue
            u, w = (a.real, b.real) if abs(a.real-2) < abs(b.real-2) else (b.real, a.real)
            d.append((u-2, w))
        nEE[sum(o['type'] == 'EE' for o in v)] += 1
        if None in d: continue
        ratios.append(d[0][0]/d[1][0]); other.append(abs(d[0][1]-d[1][1]))
    r = np.array(ratios)
    print(f"{cat}: {len(dist)} distinct orbits, {len(two)} tight doublets; EE members per doublet: {dict(nEE)}; real-index doublets: {len(r)}")
    print(f"   ratio of (index-2) between partners (index nearest +2): negative in {np.sum(r<0)} of {len(r)}; |ratio+1| < 0.05 in {np.sum(np.abs(r+1)<0.05)}; < 0.3 in {np.sum(np.abs(r+1)<0.3)};  median ratio {np.median(r):.4f}")
    print(f"   the other index differs between partners by: median {np.median(other):.1e}, max {np.max(other):.1e}")
    print("   ratios:", np.array2string(np.sort(r), precision=3, max_line_width=200))
