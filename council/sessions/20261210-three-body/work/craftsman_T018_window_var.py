# CRAFTSMAN T018: is the time between consecutive syzygies a function of the local syzygy pattern?
# For an edge (i,i+1), take the window of pass/turn types typ[i-r+1 .. i+r] (2r types; equivalent to the syzygy
# window s[i-r .. i+r+1] up to S3), canonical under reversal. Report the pooled within-class std of tau
# (= sqrt of the conditional variance), the R^2 of the class means, and a 2-fold out-of-sample version
# (class means from even-indexed orbits, evaluated on odd-indexed orbits). A Hoelder roof function predicts the
# conditional std -> 0 geometrically in r.
import json, sys, numpy as np
from collections import defaultdict
W = __file__.rsplit('/', 1)[0]; sys.path.insert(0, W)
from craftsman_T018_analyze_times import good
edges = []   # (orbit index, list of types around, tau)
for oi, (o, ev) in enumerate(good):
    n = len(ev); s = [m for t, m in ev]; t = [x for x, m in ev]; sc = abs(o['E'])**1.5
    typ = ''.join('R' if s[(i-1) % n] == s[(i+1) % n] else 'P' for i in range(n))
    tt = typ*3
    for i in range(n):
        tau = ((t[(i+1) % n]-t[i]) % o['T'])*sc
        edges.append((oi, tt[n+i-12:n+i+14], tau))   # positions i-12 .. i+13 (edge = positions 12,13)
tau = np.array([e[2] for e in edges]); orb = np.array([e[0] for e in edges])
print(f'edges {len(tau)}, total std of tau {tau.std():.4f}, mean {tau.mean():.4f}')
print(' r  window  classes  in-sample cond.std  R^2   | 2-fold OOS rms  (cover)')
for r in range(1, 12):
    keys = []
    for oi, w, x in edges:
        k = w[12-r+1:12+r+1]; keys.append(min(k, k[::-1]))
    keys = np.array(keys)
    groups = defaultdict(list)
    for k, x in zip(keys, tau): groups[k].append(x)
    mu = {k: np.mean(v) for k, v in groups.items()}
    pred = np.array([mu[k] for k in keys]); res = tau - pred
    # out-of-sample: fit on even orbits, test on odd orbits
    tr = orb % 2 == 0; g2 = defaultdict(list)
    for k, x in zip(keys[tr], tau[tr]): g2[k].append(x)
    m2 = {k: np.mean(v) for k, v in g2.items()}
    te = ~tr; cov = np.array([k in m2 for k in keys[te]])
    oos = np.array([x - m2[k] for k, x in zip(keys[te], tau[te]) if k in m2])
    print(f'{r:2d}  {2*r:4d}    {len(groups):6d}   {res.std():.4f}          {1-res.var()/tau.var():.3f} | {np.sqrt(np.mean(oos**2)):.4f}  ({cov.mean()*100:.1f}%)')
