"""CRAFTSMAN T012 (c): the Sofia `stable` column.  Orbits are grouped into (i) identical orbits (T* equal to 1e-18 relative:
the same orbit met twice on the symmetry section), (ii) resonance multiplets (same k, T* within 2e-6 relative).
Question: where in its multiplet does the stable orbit sit?"""
import csv, sys, numpy as np
from mpmath import mp, mpf
mp.dps = 34
D = '../../20261210-three-body/work/data/'
T8 = mpf('0.92376812507245496961702104423909e1')
def load(fn):
    R = []
    for r in csv.DictReader(open(D+fn)):
        R.append(dict(N=int(r['N']), k=int(r['k']), Ts=mpf(r['Tstar']), st=int(r['stable']), ch=int(r['choreo'])))
    return R
for fn in ['sofia_sat821.csv', 'sofia_chor462.csv']:
    R = load(fn); R.sort(key=lambda r: (r['k'], r['Ts']))
    # (i) merge identical orbits
    U = []
    for r in R:
        if U and U[-1]['k'] == r['k'] and abs(r['Ts']/U[-1]['Ts']-1) < mpf(10)**-18:
            U[-1]['mult'] += 1; U[-1]['sts'].append(r['st'])
        else:
            U.append(dict(r, mult=1, sts=[r['st']]))
    incons = [u for u in U if len(set(u['sts'])) > 1]
    print(f"===== {fn}: {len(R)} entries -> {len(U)} distinct orbits (T* to 18 digits); {sum(u['mult']==2 for u in U)} listed twice, {sum(u['mult']>2 for u in U)} more than twice;"
          f" stable-flag disagreement inside a merged orbit: {len(incons)}")
    for u in incons[:6]: print("      disagreement: k=%d N=%d e=%s flags=%s" % (u['k'], u['N'], mp.nstr(u['Ts']/(u['k']*T8)-1, 8), u['sts']))
    for u in U: u['st1'] = max(u['sts']); u['e'] = u['Ts']/(u['k']*T8)-1
    print(f"   distinct orbits: {len(U)}, stable {sum(u['st1'] for u in U)}; above the eight line (e>0): {sum(u['e']>0 for u in U)}, of which stable {sum(u['st1'] for u in U if u['e']>0)}")
    # (ii) multiplets
    for tol in [2e-6, 2e-8]:
        C = []
        for u in U:
            if C and C[-1][-1]['k'] == u['k'] and abs(u['Ts']/C[-1][-1]['Ts']-1) < tol: C[-1].append(u)
            else: C.append([u])
        sizes = {}
        for c in C: sizes[len(c)] = sizes.get(len(c), 0)+1
        print(f"   multiplets at relative tolerance {tol:g}: sizes {dict(sorted(sizes.items()))}")
        # position of stable orbits
        pos = {}
        for c in C:
            if len(c) >= 2:
                key = (len(c), tuple(u['st1'] for u in c)); pos[key] = pos.get(key, 0)+1
        for key in sorted(pos, key=lambda t: (t[0], -pos[t])):
            print(f"      size {key[0]}: stability pattern by increasing T* {key[1]} : {pos[key]} multiplets")
        if tol == 2e-6:
            lows = sum(1 for c in C if len(c) == 2 and (c[0]['st1'], c[1]['st1']) == (1, 0)); highs = sum(1 for c in C if len(c) == 2 and (c[0]['st1'], c[1]['st1']) == (0, 1))
            print(f"      doublets with exactly one stable member: lower-T* stable {lows}, upper-T* stable {highs}")
            # splitting sizes
            sp = [float(abs(c[1]['Ts']/c[0]['Ts']-1)) for c in C if len(c) == 2]
            if sp: print(f"      doublet splittings (relative): median {np.median(sp):.2e}, min {min(sp):.2e}, max {max(sp):.2e}")
    # stability against the depth below the eight line
    e = np.array([float(u['e']) for u in U]); st = np.array([u['st1'] for u in U]); k = np.array([u['k'] for u in U])
    print(f"   deepest stable orbit: e = {e[st==1].min():.4e} (k={k[st==1][np.argmin(e[st==1])]}); orbits deeper than that: {(e<e[st==1].min()).sum()} (all unstable); overall e range [{e.min():.3e}, {e.max():.3e}]")
    for lo, hi in [(-1, -2e-3), (-2e-3, -1e-3), (-1e-3, -3e-4), (-3e-4, -1e-4), (-1e-4, -3e-5), (-3e-5, -1e-5), (-1e-5, 0), (0, 1)]:
        s = (e >= lo) & (e < hi)
        if s.sum(): print(f"      e in [{lo:8.1e},{hi:8.1e}): {s.sum():4d} orbits, stable {st[s].sum():3d} ({100*st[s].mean():.0f}%)")
