"""CRAFTSMAN T013: two symmetry laws on the Li-Liao equal-mass census.
(1) Square law: an orbit with a forward symmetry of order d (x(t+T/d) = g x(t)) has P_red = Q^d, so its indices are
    a = alpha^2 - 2 (d = 2): a >= -2 for real alpha, i.e. no inverse-hyperbolic index and no period doubling at the full period.
(2) Reduced-length law: stability odds as a function of T*_red = T*/d (d = order of the forward symmetry group)."""
import numpy as np, json, os, sys, collections
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_census_analysis as A
rows, bad = A.load('liao')
D1 = A.D1
sym = {}
for l in open(D1+'craftsman_T040_symstab_liao.jsonl'):
    d = json.loads(l)
    if d.get('bad'): continue
    thr = max(1e-3, 5*d['closure']); s = [e for e in d['res'] if e[4] < thr]
    sym[d['key']] = dict(nsym=1+len(s), nfwd=1+sum(1 for e in s if e[3] == 0), names=tuple(sorted(e[0] for e in s)))
for o in rows:
    s = sym.get(o['key']); o['nfwd'] = s['nfwd'] if s else None; o['nsym'] = s['nsym'] if s else None
rows = [o for o in rows if o['nfwd']]
print(f"{len(rows)} orbits with resolved monodromy and symmetry group; forward-symmetry orders: {dict(collections.Counter(o['nfwd'] for o in rows))}")
print("(1) square law: number of indices below -2 (inverse hyperbolic), and of complex quadruplets, by forward order d")
for d in sorted(set(o['nfwd'] for o in rows)):
    R = [o for o in rows if o['nfwd'] == d]
    nI = sum(o['type'].count('I') for o in R); nCU = sum(o['type'] == 'CU' for o in R)
    mn = min(min(o['a'][0], o['b'][0]) for o in R if o['type'] != 'CU')
    print(f"    d={d}: {len(R)} orbits, {2*len(R)} indices: {nI} inverse hyperbolic, {nCU} complex quadruplets; smallest real index {mn:+.4f}; types {dict(collections.Counter(o['type'] for o in R))}")
print("(2) reduced length T*_red = T*/d:  robustly stable S / marginal M / unstable U")
ed = [0, 25, 50, 75, 100, 150, 200, 300, 1000]
for lab, sel in (('d = 1 (class II)', lambda o: o['nfwd'] == 1), ('d = 2 (class I)', lambda o: o['nfwd'] == 2), ('all', lambda o: True)):
    print(f"   {lab}")
    for i in range(len(ed)-1):
        R = [o for o in rows if sel(o) and ed[i] <= o['Ts']/o['nfwd'] < ed[i+1]]
        if not R: continue
        c = collections.Counter(A.cat3(o) for o in R)
        g = np.median([A.growth(o) for o in R]); 
        print(f"      T*_red in [{ed[i]:4d},{ed[i+1]:4d}): n={len(R):4d}  S={c['S']:3d} ({100*c['S']/len(R):5.1f}%)  M={c['M']:3d}  U={c['U']:3d}   median growth ln|lambda|max = {g:6.2f}   median per unit T*_red = {np.median([A.growth(o)/(o['Ts']/o['nfwd']) for o in R]):.4f}")
# growth-rate law: Lyapunov exponent per unit T* by class
for d in (1, 2, 6):
    R = [o for o in rows if o['nfwd'] == d and A.cat3(o) == 'U']
    if R: print(f"   unstable orbits, d={d}: median ln|lambda|max / T* = {np.median([A.growth(o)/o['Ts'] for o in R]):.4f};  / T*_red = {np.median([A.growth(o)/(o['Ts']/d) for o in R]):.4f}   (n={len(R)})")
