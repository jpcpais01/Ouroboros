"""CRAFTSMAN T002: first look at the 'satellite period law' T*_sat/k - T*_8 ~ (1/4) dtheta^T tau^{-1} dtheta.
For every satellite of the eight (Hristov et al., 821 + 462 trivial choreographies): k, e = T*/(k T8) - 1, and
y = p2/k - nu2 for the nearest p2 (nu2 = 0.298093, nu1 = 0.00842272: Simo's rotation numbers of the eight)."""
import csv, collections, numpy as np
from mpmath import mpf, mp
mp.dps = 40
T8 = mpf('9.2376812507245496961702104423909692174138850395881431264638892770908713')
nu1, nu2 = 0.00842272, 0.298093
W = 'council/sessions/20261210-three-body/work/data/'
rows = []
for f in ('sofia_sat821.csv', 'sofia_chor462.csv'):
    for r in csv.DictReader(open(W + f)):
        k = int(r['k']); e = float(mpf(r['Tstar']) / (k * T8) - 1)
        rows.append((k, e, f[6:9], r.get('stable', '?')))
rows = sorted(set(rows))
by = collections.defaultdict(list)
for k, e, f, s in rows: by[k].append(e)
print("k  n  y=p2/k-nu2   max e      max e / y^2    min e      1/k-nu1")
xs, ys = [], []
for k in sorted(by):
    if k == 1: continue
    p2 = round(k * nu2); y = p2 / k - nu2
    v = sorted(set(by[k]))
    print(f"{k:4d} {len(v):3d}  {y:+.5f}  {v[-1]:+.3e}  {v[-1]/y**2:+9.3f}  {v[0]:+.3e}  {1/k-nu1:+.5f}")
