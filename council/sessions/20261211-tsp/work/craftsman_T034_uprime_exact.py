"""CRAFTSMAN T034: exact test of VISIONARY's Theorem U' (T030) on his own generator (visionary_T027_starclass.gen).

For every generated point x (exact rationals, subtour feasibility re-checked exactly by his subtour_ok):
  star = True  (every cycle of the hierarchy keeps a singleton): an EXACT convex combination of Hamiltonian cycles of supp(x)
               equal to x is produced (float LP for a basis, then Gaussian elimination over Q on the basic columns; the
               identity sum lambda_H chi^H = x, lambda >= 0, sum lambda = 1 is checked with Fractions).
  star = False (control): either such a combination, or an EXACT separating cost: rational w >= 0 on supp(x) with
               min over ALL Hamiltonian cycles of w(H) > w.x  (so x is outside the Hamiltonian hull; note this is 'outside
               the hull of Hamiltonian cycles of the support', i.e. rho_CV > 1 for tours without doubling... the value printed
               is only the Hamiltonian one).
Usage: python3 craftsman_T034_uprime_exact.py points seed
"""
import sys, random
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
import visionary_T027_starclass as vs


def solve_exact(cols, b):
    """one exact solution of cols * lam = b (free variables 0), or None if inconsistent"""
    r, k = len(b), len(cols)
    M = [[Fr(cols[j][i]) for j in range(k)] + [b[i]] for i in range(r)]; piv = []; row = 0
    for c in range(k):
        p = next((i for i in range(row, r) if M[i][c] != 0), None)
        if p is None:
            continue
        M[row], M[p] = M[p], M[row]; d = M[row][c]; M[row] = [v / d for v in M[row]]
        for i in range(r):
            if i != row and M[i][c] != 0:
                f = M[i][c]; M[i] = [v - f * w for v, w in zip(M[i], M[row])]
        piv.append(c); row += 1
    if any(M[i][k] != 0 for i in range(row, r)):
        return None
    lam = [Fr(0)] * k
    for i, c in enumerate(piv):
        lam[c] = M[i][k]
    return lam


def test(x, n):
    E = sorted(x); idx = {e: i for i, e in enumerate(E)}; H = vs.ham_cycles(x, n)
    if not H:
        return 'no Hamiltonian cycle'
    cols = []
    for h in H:
        c = [0] * len(E)
        for i in range(n):
            c[idx[tuple(sorted((h[i], h[(i + 1) % n])))]] = 1
        cols.append(c)
    A = np.array(cols, dtype=float).T; xb = [x[e] for e in E]
    # min rho: A lam <= rho x, sum lam = 1
    res = linprog(np.r_[np.zeros(len(H)), 1.0], A_ub=np.hstack([A, -np.array([[float(v)] for v in xb])]), b_ub=np.zeros(len(E)),
                  A_eq=np.r_[np.ones(len(H)), 0.0][None, :], b_eq=[1.0], bounds=[(0, None)] * (len(H) + 1), method='highs-ds')
    lam = res.x[:len(H)]
    if res.fun <= 1 + 1e-7:
        sup = [j for j in range(len(H)) if lam[j] > 1e-9]
        sol = solve_exact([cols[j] for j in sup], xb)
        if sol is not None and all(v >= 0 for v in sol) and sum(sol) == 1 and \
                all(sum(cols[j][i] * v for j, v in zip(sup, sol)) == xb[i] for i in range(len(E))):
            return 'in hull (exact combination, %d cycles)' % sum(1 for v in sol if v)
        return 'UNDECIDED (float says in hull)'
    w = np.clip(-res.ineqlin.marginals, 0, None)
    for d in (60, 1000, 10**5, 10**7):
        wf = [Fr(float(v)).limit_denominator(d) for v in w]
        if min(sum(wf[i] for i in range(len(E)) if c[i]) for c in cols) > sum(wi * xi for wi, xi in zip(wf, xb)):
            return 'outside hull (exact separating cost)'
    return 'UNDECIDED (float says outside)'


if __name__ == '__main__':
    pts, seed = int(sys.argv[1]), int(sys.argv[2]); random.seed(seed)
    for star in (True, False):
        out = {}; dens = set()
        for _ in range(pts):
            n = random.choice([6, 7, 8, 9, 10]); x = vs.gen(n, star)
            assert vs.subtour_ok(x, n)
            dens |= {c.denominator for c in x.values()}
            v = test(x, n).split(' (')[0] if False else test(x, n)
            key = v.split(',')[0].split(' (exact combination')[0]
            out[key] = out.get(key, 0) + 1
        print(f"seed {seed} star={star}: {pts} points n=6..10, max denominator {max(dens)}: {out}", flush=True)
