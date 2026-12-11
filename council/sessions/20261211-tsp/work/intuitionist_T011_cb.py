"""INTUITIONIST T011, test of Conjecture CB: is (1/2)chi^E >= a convex combination of COTREE-BRIDGELESS spanning trees?
(T cotree-bridgeless: G-T has no bridge.)  LP: minimise the maximum edge marginal over laws on such trees.
Also checks the linear identity P[S hit | T] = 1 - (t+beta)/4 for the unbiased cotree join (all trees, all 4-cuts)."""
import sys, itertools
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, '.')
from intuitionist_T00X_cycle_removal import edges_from_mult, connected, cuts, all_mult
from intuitionist_T011_cotree import cyc_basis, gf2rank, envelope

def cb(n, E):
    m = len(E); full = (1 << m) - 1
    C = cuts(n, E)
    if min(c[2] for c in C) < 4: return None
    tight = [c for c in C if c[2] == 4]
    cols = []; ntrees = 0; dev = 0.0
    for comb in itertools.combinations(range(m), n - 1):
        T = sum(1 << k for k in comb)
        if not connected(n, E, T): continue
        ntrees += 1
        K = full ^ T; B = cyc_basis(n, E, K); nb = 0
        for b in B: nb |= b
        bridges = K & ~nb
        for (_, em, _) in tight:
            t = bin(T & em).count('1'); beta = bin(bridges & em).count('1'); r = gf2rank([b & em for b in B])
            dev = max(dev, abs((1 - 2.0 ** (-r)) - (1 - (t + beta) / 4)))
        if bridges == 0:
            cols.append([1.0 if T >> k & 1 else 0.0 for k in range(m)])
    if not cols: return ntrees, 0, None, dev
    P = np.array(cols).T; k = P.shape[1]
    A = np.hstack([P, -np.ones((m, 1))]); Aeq = np.hstack([np.ones((1, k)), np.zeros((1, 1))])
    c = np.zeros(k + 1); c[-1] = 1
    res = linprog(c, A_ub=A, b_ub=np.zeros(m), A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * (k + 1), method='highs')
    return ntrees, k, res.fun, dev

if __name__ == '__main__':
    for kk in (0, 1):
        n, M = envelope(kk); E = edges_from_mult(M); r = cb(n, E)
        print(f"E_{kk} n={n}: trees={r[0]} cotree-bridgeless={r[1]} min max-marginal={r[2]:.6f} ((n-1)/(2n)={(n-1)/(2*n):.6f}) identity dev={r[3]:.1e}")
    for n in range(3, 8):
        vals = []
        for M in all_mult(n):
            E = edges_from_mult(M); r = cb(n, E)
            if r is None: continue
            vals.append(r)
        mm = [v[2] for v in vals if v[2] is not None]
        print(f"n={n}: {len(vals)} graphs; graphs with no cotree-bridgeless tree: {sum(1 for v in vals if v[2] is None)}; "
              f"max over graphs of (min max-marginal) = {max(mm):.6f}; (n-1)/(2n)={(n-1)/(2*n):.6f}; identity dev={max(v[3] for v in vals):.1e}")
