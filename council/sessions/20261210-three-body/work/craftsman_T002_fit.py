"""Fit the scale-invariant period T* = T|E|^{3/2} of the Li-Liao 2017 orbits
against cyclic 2-letter (and 3-letter) factor counts of the free-group word."""
import json, os, numpy as np, itertools, collections
here = os.path.dirname(os.path.abspath(__file__))
D = [p for p in json.load(open(os.path.join(here, 'data/liliao2017.json'))) if p['word'] and len(p['word']) == p['Lf']]
print('orbits used', len(D))
# recompute E and T* from ICs as a sanity check of the table
def energy(v1, v2):
    K = 0.5*(2*(v1*v1+v2*v2) + 4*(v1*v1+v2*v2))
    U = 1/2 + 1 + 1   # pairs: |r1-r2|=2, |r1-r3|=1, |r2-r3|=1
    return K - U
err = max(abs(p['T']*abs(energy(p['v1'], p['v2']))**1.5 - p['Tstar']) for p in D)
print('max |T|E|^1.5 - T*_table| =', err)
Ts = np.array([p['Tstar'] for p in D]); Lf = np.array([p['Lf'] for p in D])
r = Ts/Lf
print('T*/Lf: mean %.4f sd %.4f min %.4f max %.4f' % (r.mean(), r.std(), r.min(), r.max()))
def cyc_factors(w, k):
    n = len(w); ww = w + w[:k-1]
    return collections.Counter(ww[i:i+k] for i in range(n))
def ptype(xy):
    x, y = xy
    if x == y: return 'same'
    if x.lower() == y.lower(): return 'inverse'
    return 'samecase' if (x.isupper() == y.isupper()) else 'mixed'
feats = ['same', 'samecase', 'mixed', 'inverse']
X = np.array([[sum(c for f, c in cyc_factors(p['word'], 2).items() if ptype(f) == t) for t in feats] for p in D], float)
print('inverse pairs present (non-reduced)?', X[:, 3].sum())
X = X[:, :3]
for name, M in [('Lf only', Lf[:, None].astype(float)), ('3 pair types', X)]:
    c, res, *_ = np.linalg.lstsq(M, Ts, rcond=None)
    pred = M @ c; e = Ts - pred
    print(name, 'coef', np.round(c, 4), 'rms resid %.3f  max %.3f  rel rms %.4f' % (np.sqrt((e**2).mean()), abs(e).max(), np.sqrt(((e/Ts)**2).mean())))
# by class
for cl in sorted(set(p['cls'] for p in D)):
    m = np.array([p['cls'] == cl for p in D])
    print(cl, m.sum(), 'T*/Lf mean %.4f sd %.4f' % (r[m].mean(), r[m].std()))
# 'syllable' structure: maximal runs of alternating same-case letters
print('fraction of pair types overall:', X.sum(0)/X.sum())
