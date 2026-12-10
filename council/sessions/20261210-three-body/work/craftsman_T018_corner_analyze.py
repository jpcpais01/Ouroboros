# CRAFTSMAN T018: analysis of corner-to-corner per-syzygy times sigma_i (see craftsman_T018_corner.py).
import json, numpy as np
from collections import defaultdict
W = __file__.rsplit('/', 1)[0]
data = json.load(open(W + '/data/craftsman_T018_corner.bin'))
recs = []   # (orbit idx, types string around, sigma, depth before, depth after)
for oi, o in enumerate(data):
    s, tc, T, sc, dep = o['s'], o['tc'], o['T'], abs(o['E'])**1.5, o['depth']; n = len(s)
    typ = ''.join('R' if s[(i-1) % n] == s[(i+1) % n] else 'P' for i in range(n)); M = 25//n + 2; tt = typ*(2*M+1)
    sig = [((tc[i] - tc[i-1]) % T)*sc for i in range(n)]     # syzygy i lies between corners i-1 and i
    assert abs(sum(sig) - T*sc) < 1e-6*T*sc
    for i in range(n): recs.append((oi, tt[M*n+i-10:M*n+i+11], sig[i], dep[i-1], dep[i]))
sig = np.array([r[2] for r in recs]); orb = np.array([r[0] for r in recs])
print(f'orbits {len(data)}, syzygies {len(sig)}; corner-to-corner time sigma: mean {sig.mean():.4f}, std {sig.std():.4f}')
for t in 'PR':
    a = np.array([r[2] for r in recs if r[1][10] == t])
    print(f'  {t}: n={len(a)} mean {a.mean():.4f} median {np.median(a):.4f} std {a.std():.4f} p05 {np.quantile(a,.05):.4f} p95 {np.quantile(a,.95):.4f}')
print(' r  window classes  cond.std   R^2   2-fold OOS rms')
for r in range(0, 10):
    keys = []
    for rec in recs:
        k = rec[1][10-r:10+r+1]; keys.append(min(k, k[::-1]))
    keys = np.array(keys); g = defaultdict(list); g2 = defaultdict(list)
    for k, x, oi in zip(keys, sig, orb):
        g[k].append(x)
        if oi % 2 == 0: g2[k].append(x)
    mu = {k: np.mean(v) for k, v in g.items()}; m2 = {k: np.mean(v) for k, v in g2.items()}
    res = sig - np.array([mu[k] for k in keys])
    oos = [x - m2[k] for k, x, oi in zip(keys, sig, orb) if oi % 2 == 1 and k in m2]
    print(f'{r:2d}  {2*r+1:4d}  {len(g):6d}   {res.std():.4f}   {1-res.var()/sig.var():.3f}   {np.sqrt(np.mean(np.square(oos))):.4f}')
# dependence on the corner depths (continuous, non-topological variable)
d = np.array([np.log10(min(r[3], r[4])) for r in recs]); isP = np.array([r[1][10] == 'P' for r in recs])
print('pass syzygies: mean sigma by log10(min adjacent corner depth rho=r_xy^2/I):')
for lo in np.arange(-6, 0.5, 0.5):
    m = isP & (d >= lo) & (d < lo+0.5)
    if m.sum() > 50: print(f'   [{lo:5.1f},{lo+0.5:5.1f}) n={m.sum():6d} mean {sig[m].mean():.4f} std {sig[m].std():.4f}')
# orbit-level check of the pass/turn law using these times
P = np.array([sum(1 for i in range(len(o['s'])) if o['s'][i-1] != o['s'][(i+1) % len(o['s'])]) for o in data])
