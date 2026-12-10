# HERETIC T019 (F): mass-dependent hierarchical Kepler law on Li-Jing-Liao 2018 (m1=m2=1, m3 varies).
# Binary {i,j} episode with a syzygies; outer body k:  F_ij(a)^{2/3} = (K_ij a/2)^{2/3} + K_k^{2/3},
#   K_ij = pi (m_i m_j)^{3/2} / sqrt(2(m_i+m_j))   (scale-invariant Kepler period of the pair),
#   K_k  = pi (m_k M)^{3/2} / sqrt(2(m_k+M)), M = m_i+m_j  (third body about the pair).
import numpy as np
from collections import defaultdict
from heretic_T019_common import *
def Kp(a, b): return np.pi*(a*b)**1.5/np.sqrt(2*(a+b))
def Fpair(a, pair, m):
    i, j = sorted(pair); k = ({1, 2, 3}-{i, j}).pop()
    Kij = Kp(m[i], m[j]); Kk = Kp(m[k], m[i]+m[j])
    return ((Kij*a/2)**(2/3) + Kk**(2/3))**1.5
U = load_unequal(); g = defaultdict(list)
for r in U: g[r['m3']].append(r)
def rr(X, c, y): e = (X@c-y)/y; return np.sqrt(np.mean(e**2))*100
def cv(X, y, k=10):
    idx = np.arange(len(y)); rng = np.random.default_rng(0); rng.shuffle(idx); errs = np.empty(len(y))
    for f in range(k):
        te = idx[f::k]; tr = np.setdiff1d(idx, te)
        c, *_ = np.linalg.lstsq(X[tr]/y[tr, None], np.ones(len(tr)), rcond=None); errs[te] = (X[te]@c-y[te])/y[te]
    return np.sqrt(np.mean(errs**2))*100
print(' m3    N   corner law aP+b12R12+b13R13 (3p) | Kepler: c1*P + sum[F_pair(a)-F_pair(1)] (1p) | + free g (2p) g | + c12/c13 split of passes? ')
for m3 in sorted(g):
    rows = g[m3]
    if len(rows) < 30: continue
    m = {1: 1.0, 2: 1.0, 3: m3}
    y = np.array([r['Ts'] for r in rows]); Xc = []; Xk = []
    for r in rows:
        d = digits(r['s'])
        if d is None: Xc.append([0, 0, 0]); Xk.append([0, 0]); continue
        P = len(d); R12 = sum(a-1 for a, p in d if p == frozenset({1, 2})); R13 = sum(a-1 for a, p in d if p and p != frozenset({1, 2}))
        Xc.append([P, R12, R13]); Xk.append([P, sum(Fpair(a, p, m)-Fpair(1, p, m) for a, p in d if p)])
    Xc = np.array(Xc, float); Xk = np.array(Xk, float)
    ok = Xc[:, 0] > 0; y = y[ok]; Xc = Xc[ok]; Xk = Xk[ok]
    c1 = np.linalg.lstsq(Xk[:, :1]/y[:, None], 1 - Xk[:, 1]/y, rcond=None)[0]
    e1 = (Xk[:, 0]*c1[0] + Xk[:, 1] - y)/y
    # 1-parameter CV
    idx = np.arange(len(y)); errs = np.empty(len(y))
    for f in range(10):
        te = idx[f::10]; tr = np.setdiff1d(idx, te)
        cc = np.linalg.lstsq(Xk[tr, :1]/y[tr, None], 1 - Xk[tr, 1]/y[tr], rcond=None)[0]; errs[te] = (Xk[te, 0]*cc[0] + Xk[te, 1] - y[te])/y[te]
    cg = np.linalg.lstsq(Xk/y[:, None], np.ones(len(y)), rcond=None)[0]
    print(f'{m3:4.2f} {len(y):4d}   {cv(Xc, y):5.2f}% (CV)                       | {np.sqrt(np.mean(errs**2))*100:5.2f}% (CV) c1={c1[0]:.3f}          | {cv(Xk, y):5.2f}% g={cg[1]:.3f} ')
