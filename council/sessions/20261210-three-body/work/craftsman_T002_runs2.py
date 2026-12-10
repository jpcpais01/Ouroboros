"""Run-length models with memory for alternating words: T* = sum_i g(k_i,...,k_{i+m-1}) over
cyclic windows of m consecutive case-runs.  Cross-validated (20 random half splits)."""
import json, os, numpy as np, collections
here = os.path.dirname(os.path.abspath(__file__))
from craftsman_T002_runs import runs, alternating  # noqa (re-runs that script's printout)
D = [p for p in json.load(open(os.path.join(here, 'data/liliao2017.json'))) if p['word'] and len(p['word']) == p['Lf'] and alternating(p['word'])]
Ts = np.array([p['Tstar'] for p in D]); R = [runs(p['word']) for p in D]
rng = np.random.default_rng(2); splits = [rng.permutation(len(D)) for _ in range(20)]
print('\nm(runs)  #feat  full-fit rel rms  full-fit abs max  CV test rel rms  CV test abs rms')
for m in range(1, 5):
    def feats(r):
        n = len(r); rr = r * (m + 1)
        return collections.Counter(tuple(rr[i:i+m]) for i in range(n))
    F = [feats(r) for r in R]; keys = sorted(set(k for f in F for k in f)); ix = {k: i for i, k in enumerate(keys)}
    X = np.zeros((len(D), len(keys)))
    for i, f in enumerate(F):
        for k, v in f.items(): X[i, ix[k]] = v
    c, *_ = np.linalg.lstsq(X, Ts, rcond=None); e = Ts - X @ c
    te, ta = [], []
    for perm in splits:
        a, b = perm[:len(D)//2], perm[len(D)//2:]
        lam = 1e-3; ca = np.linalg.solve(X[a].T @ X[a] + lam*np.eye(len(keys)), X[a].T @ Ts[a]); eb = Ts[b] - X[b] @ ca
        te.append(np.sqrt(((eb/Ts[b])**2).mean())); ta.append(np.sqrt((eb**2).mean()))
    print('%d  %4d   %.2e   %.3f   %.2e   %.3f' % (m, len(keys), np.sqrt(((e/Ts)**2).mean()), abs(e).max(), np.median(te), np.median(ta)))
