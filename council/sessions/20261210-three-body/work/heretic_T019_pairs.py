# HERETIC T019: does a nearest-neighbour digit interaction (Gibbs/Livsic 2-block roof) unify the two equal-mass catalogues?
# Model: T* = sum_j c(a_j) + sum_j d({b(a_j), b(a_{j+1})}),  c(a) = c1 + g*(F(a)-F(1)) + eps*[a>=3 odd]  (Kepler shape)
# b(a) = bin of digit {1,2,3,>=4}; d symmetric 4x4 (10 params).  Fit on one catalogue, test on the other, and jointly.
import numpy as np, itertools
from heretic_T019_common import *
from heretic_T019_kepler_runs import F, feats
eu = [r for r in load_euler() if r['nst'] == 0]; li = load_liao()
De = feats(eu); Dl = feats(li)
eu = [r for r, d in zip(eu, De) if d]; De = [d for d in De if d]
ye = np.array([r['Ts'] for r in eu]); yl = np.array([r['Ts'] for r in li])
B = lambda a: min(a, 4) - 1
pairs = [(i, j) for i in range(4) for j in range(i, 4)]
def X(D, inter=True, parity=True):
    rows = []
    for ds in D:
        n = len(ds); row = [n, sum(F(a)-F(1) for a in ds)]
        if parity: row.append(sum(1 for a in ds if a >= 3 and a % 2))
        if inter:
            cnt = dict.fromkeys(pairs, 0)
            for j in range(n):
                p = tuple(sorted((B(ds[j]), B(ds[(j+1) % n])))); cnt[p] += 1
            row += [cnt[p] for p in pairs]
        rows.append(row)
    return np.array(rows, float)
def rr(Xm, c, y): e = (Xm@c-y)/y; return np.sqrt(np.mean(e**2))*100
for inter in (False, True):
    Xe, Xl = X(De, inter), X(Dl, inter)
    # the 'n' column is collinear with the pair counts (sum of pair counts = n): drop it when inter
    if inter: Xe, Xl = Xe[:, 1:], Xl[:, 1:]
    ce, *_ = np.linalg.lstsq(Xe, ye, rcond=None); cl, *_ = np.linalg.lstsq(Xl, yl, rcond=None)
    Xj = np.r_[Xe, Xl]; yj = np.r_[ye, yl]; w = np.r_[np.full(len(ye), 1/len(ye)), np.full(len(yl), 1/len(yl))]
    cj, *_ = np.linalg.lstsq(Xj*np.sqrt(w)[:, None]/yj[:, None], np.sqrt(w), rcond=None)   # relative-error weighted joint fit
    tag = 'with n.n. digit interaction' if inter else 'single-digit roof        '
    print(f'{tag}: Euler fit {rr(Xe,ce,ye):.2f}% -> LL {rr(Xl,ce,yl):.2f}% | LL fit {rr(Xl,cl,yl):.2f}% -> Euler {rr(Xe,cl,ye):.2f}% | joint: Euler {rr(Xe,cj,ye):.2f}% LL {rr(Xl,cj,yl):.2f}%')
    if inter:
        print('   joint coefficients: Kepler g=%.3f parity=%.3f' % (cj[0], cj[1]))
        for p, v in zip(pairs, cj[2:]): print(f'     pair ({p[0]+1},{p[1]+1 if p[1]<3 else "4+"}) cost {v:.3f}')
