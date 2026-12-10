"""Same as craftsman_T002_window.py but ridge-regularised deviations from a per-letter constant:
T* = c0*Lf + sum_f delta_f n_f(w), penalty lam*|delta|^2.  Cross-validated over random halves."""
import json, os, numpy as np, collections
here = os.path.dirname(os.path.abspath(__file__))
D = [p for p in json.load(open(os.path.join(here, 'data/liliao2017.json'))) if p['word'] and len(p['word']) == p['Lf']]
Ts = np.array([p['Tstar'] for p in D]); Lf = np.array([p['Lf'] for p in D], float)
def fac(w, m):
    n = len(w); ww = w * (1 + m // n + 1)
    return collections.Counter(ww[i:i+m] for i in range(n))
rng = np.random.default_rng(1)
splits = [rng.permutation(len(D)) for _ in range(20)]
print('m lam  test_rel_rms  test_abs_rms (median of 20 half-splits)')
for m in range(1, 13):
    F = [fac(p['word'], m) for p in D]
    keys = sorted(set(k for f in F for k in f)); ix = {k: i for i, k in enumerate(keys)}
    X = np.zeros((len(D), len(keys)))
    for r, f in enumerate(F):
        for k, v in f.items(): X[r, ix[k]] = v
    best = None
    for lam in [1e-3, 1e-2, 1e-1, 1, 10]:
        te, ta = [], []
        for perm in splits:
            a, b = perm[:len(D)//2], perm[len(D)//2:]
            Z = np.hstack([Lf[a, None], X[a]]); P = np.eye(Z.shape[1]) * lam; P[0, 0] = 0
            c = np.linalg.solve(Z.T @ Z + P, Z.T @ Ts[a])
            eb = Ts[b] - np.hstack([Lf[b, None], X[b]]) @ c
            te.append(np.sqrt(((eb/Ts[b])**2).mean())); ta.append(np.sqrt((eb**2).mean()))
        r = (np.median(te), np.median(ta), lam)
        if best is None or r[0] < best[0]: best = r
    print('%2d %5g  %.2e  %.3f   (#feat %d)' % (m, best[2], best[0], best[1], len(keys)))
