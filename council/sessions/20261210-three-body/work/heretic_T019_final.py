# HERETIC T019: the corrected law, fitted jointly on both equal-mass catalogues and cross-validated.
#   T* = sum_j [F(a_j) - F(1)]                (hierarchical Kepler episodes; amplitude FIXED to 1, no parameter)
#      + sum_j d(b_j, b_{j+1})                (2-block roof on digit bins {1,2,3,>=4}; 7 observed pairs)
#      + eps * #(odd digits a>=3)             (apse-orientation parity)
#      + sigma * #(syzygies removed by free reduction)   (backtracking = stutters)
import numpy as np
from heretic_T019_common import *
from heretic_T019_kepler_runs import F
B = lambda a: min(a, 4)
pairs = [(i, j) for i in range(1, 5) for j in range(i, 5)]
def feat(r):
    d = digits(r['s'])
    if d is None: return None
    a = [x for x, p in d]; n = len(a); cnt = dict.fromkeys(pairs, 0)
    for j in range(n): cnt[tuple(sorted((B(a[j]), B(a[(j+1) % n]))))] += 1
    return [cnt[p] for p in pairs] + [sum(1 for x in a if x >= 3 and x % 2), r.get('nst', 0)], sum(F(x)-F(1) for x in a)
data = []
for src, rows in [('E', load_euler()), ('L', load_liao())]:
    for r in rows:
        f = feat(r)
        if f: data.append((src, f[0], f[1], r['Ts'], r.get('nst', 0)))
src = np.array([d[0] for d in data]); X = np.array([d[1] for d in data], float); K = np.array([d[2] for d in data]); y = np.array([d[3] for d in data]); st = np.array([d[4] for d in data])
w = np.where(src == 'E', 1/np.sum(src == 'E'), 1/np.sum(src == 'L'))
def fit(m):
    A = X[m]*np.sqrt(w[m])[:, None]/y[m, None]; b = (1 - K[m]/y[m])*np.sqrt(w[m]); return np.linalg.lstsq(A, b, rcond=None)[0]
keep = X.sum(0) > 0; X = X[:, keep]; pairs = [p for p, k in zip(pairs, keep[:len(pairs)]) if k]
print('digit pairs present:', pairs, '(pair counts per column', X.sum(0)[:len(pairs)].astype(int).tolist(), ')')
c = fit(np.ones(len(y), bool)); e = (X@c + K - y)/y
rng = np.random.default_rng(1); fold = rng.integers(0, 10, len(y)); ecv = np.empty(len(y))
for f in range(10):
    cc = fit(fold != f); te = fold == f; ecv[te] = (X[te]@cc + K[te] - y[te])/y[te]
def show(lab, m):
    print(f'  {lab:40s} N={m.sum():5d}  in-sample {np.sqrt(np.mean(e[m]**2))*100:5.2f}%   10-fold CV {np.sqrt(np.mean(ecv[m]**2))*100:5.2f}%   median|CV err| {np.median(abs(ecv[m]))*100:5.2f}%')
print('joint fit coefficients:')
for p, v in zip(pairs, c[:len(pairs)]): print(f'   d{p} = {v:.4f}')
print(f'   eps (odd a>=3) = {c[len(pairs)]:.4f}   sigma (per removed syzygy) = {c[len(pairs)+1]:.4f}')
show('Li-Liao 695', src == 'L'); show('Euler, stutter-free', (src == 'E') & (st == 0)); show('Euler, with stutters', (src == 'E') & (st > 0)); show('Euler, all non-trivial', src == 'E')
print('compare frozen two-cost law (1.5675 P + 1.0911 R) on the same Euler orbits: stutter-free 3.08%, with stutters 39.6% (T018)')
