# Heretical test: is T* the hyperbolic length of the word on the thrice-punctured sphere H/Gamma(2)?
# a=[[1,2],[0,1]], b=[[1,0],[2,1]] (convention P: third cusp aB has trace -2). Exact integer traces.
import csv, numpy as np, math
from heretic_T0xx_syzygy import syz
rows = list(csv.DictReader(open('heretic_liao2017.csv')))
M = {'a': ((1, 2), (0, 1)), 'A': ((1, -2), (0, 1)), 'b': ((1, 0), (2, 1)), 'B': ((1, 0), (-2, 1))}
def mul(X, Y): return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def hyplen(w):
    X = ((1, 0), (0, 1))
    for ch in w: X = mul(X, M[ch])
    t = abs(X[0][0] + X[1][1])
    return 2 * math.acosh(t / 2) if t > 2 else 0.0
T = np.array([float(r['Tstar']) for r in rows]); ell = np.array([hyplen(r['word']) for r in rows])
seqs = [syz(r['word'], 'P') for r in rows]
P = np.array([sum(1 for i in range(len(s)) if s[i-1] != s[(i+1) % len(s)]) for s in seqs], float); R = np.array([len(s) for s in seqs]) - P
for name, X in (('T* ~ c*ell_hyp', ell[:, None]), ('T* ~ c*ell_hyp + d', np.c_[ell, np.ones_like(ell)]), ('T* ~ aP+bR', np.c_[P, R])):
    c, *_ = np.linalg.lstsq(X, T, rcond=None); rel = (T - X @ c) / T
    print(f'{name:22s} coef {np.round(c,4)} rms {np.sqrt(np.mean(rel**2)):.4f} max {np.abs(rel).max():.4f}')
c, *_ = np.linalg.lstsq(np.c_[P, R], ell, rcond=None); rel = (ell - np.c_[P, R] @ c) / ell
print('ell_hyp itself ~ aP+bR: coef', np.round(c, 4), 'rms %.4f' % np.sqrt(np.mean(rel ** 2)), ' (ratio of per-pass/per-turn: %.3f vs Newton %.3f)' % (c[0] / c[1], 1.5674 / 1.0925))
