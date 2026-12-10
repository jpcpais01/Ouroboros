"""Test: is T* a Birkhoff sum of a local function of the word?  T*(w) ~ sum_i phi(w[i-m+1..i]) (cyclic).
Features = counts of cyclic length-m factors of the word (full letters a,b,A,B).  Least squares
(min-norm) fitted on a random half, error measured on the other half.  Repeated over splits."""
import json, os, numpy as np, collections
here = os.path.dirname(os.path.abspath(__file__))
D = [p for p in json.load(open(os.path.join(here, 'data/liliao2017.json'))) if p['word'] and len(p['word']) == p['Lf']]
Ts = np.array([p['Tstar'] for p in D])
def fac(w, m):
    n = len(w); ww = w * (1 + m // n + 1)
    return collections.Counter(ww[i:i+m] for i in range(n))
rng = np.random.default_rng(1)
print('m  #features  train_rel_rms  test_rel_rms  test_max_abs (median over 20 splits)')
for m in range(1, 11):
    F = [fac(p['word'], m) for p in D]
    keys = sorted(set(k for f in F for k in f)); ix = {k: i for i, k in enumerate(keys)}
    X = np.zeros((len(D), len(keys)))
    for r, f in enumerate(F):
        for k, v in f.items(): X[r, ix[k]] = v
    tr_e, te_e, te_m = [], [], []
    for s in range(20):
        perm = rng.permutation(len(D)); a, b = perm[:len(D)//2], perm[len(D)//2:]
        c, *_ = np.linalg.lstsq(X[a], Ts[a], rcond=None)
        ea = Ts[a] - X[a] @ c; eb = Ts[b] - X[b] @ c
        tr_e.append(np.sqrt(((ea/Ts[a])**2).mean())); te_e.append(np.sqrt(((eb/Ts[b])**2).mean())); te_m.append(abs(eb).max())
    print('%2d %6d   %.2e   %.2e   %.3f' % (m, len(keys), np.median(tr_e), np.median(te_e), np.median(te_m)))
