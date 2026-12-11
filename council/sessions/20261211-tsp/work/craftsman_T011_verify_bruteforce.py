"""CRAFTSMAN T011: INDEPENDENT brute-force verification of p*(2x) and rho_T(x) for a CV graph (no cycle-space code,
no Held-Karp, no column generation).  Enumerates EVERY multiplicity vector f in {0,1,2}^(simple support edges) that is
a connected Eulerian spanning multigraph, computes its crossing vector on all tight cuts, and solves
   rho_T(x)   = min_mu max_S E[cross_S]/2                      over all such f            (doubling allowed)
   2 - p*(2x) = the same with f_e <= 1 on the half-edges (the Hamiltonian cycle C)        (tours inside 2x)
both certified exactly by rational primal/dual rounding (craftsman_T011_core.certify_maxmin).
Usage: python3 craftsman_T011_verify_bruteforce.py "partner tuple" ...
"""
import sys, ast, itertools
import numpy as np
from fractions import Fraction as Fr
from craftsman_T011_core import certify_maxmin


def run(p):
    N = len(p)
    simple = [(i, i + 1) for i in range(N - 1)] + [(0, N - 1)] + [(i, p[i]) for i in range(N) if p[i] > i]
    cap1 = N                                    # first N simple edges are half-edges (capacity 1 inside 2x)
    m = len(simple)
    xval = [Fr(1, 2)] * N + [Fr(1)] * (m - N)
    # tight cuts by brute force over vertex subsets (x(delta(S)) = 2), S not containing N-1
    tight = []
    for S in range(1, 1 << (N - 1)):
        dl = [k for k, (u, v) in enumerate(simple) if ((S >> u) ^ (S >> v)) & 1]
        val = sum(xval[k] for k in dl)
        assert val >= 2, "not in the subtour polytope"
        if val == 2:
            tight.append(dl)
    T = len(tight)
    D = np.zeros((T, m), dtype=np.int64)
    for s, dl in enumerate(tight):
        D[s, dl] = 1
    cols_all = set(); cols_in = set()
    # enumerate parity patterns z (edges of odd multiplicity) = even subgraphs of the simple graph, by brute force on 2^m
    Z = np.arange(1 << m, dtype=np.int64)
    deg = np.zeros((N, 1 << m), dtype=np.int8)
    for k, (u, v) in enumerate(simple):
        b = ((Z >> k) & 1).astype(np.int8); deg[u] ^= b; deg[v] ^= b
    even = Z[(deg == 0).all(axis=0)]
    del deg
    for z in even:
        z = int(z)
        free = [k for k in range(m) if not (z >> k) & 1]
        nf = len(free)
        sub = np.arange(1 << nf, dtype=np.int64)
        dmask = np.zeros(1 << nf, dtype=np.int64)          # edges with multiplicity 2
        for i, k in enumerate(free):
            dmask |= ((sub >> i) & 1) << k
        pres = dmask | z
        reach = np.ones(1 << nf, dtype=np.int64)
        while True:
            old = reach.copy()
            for k, (u, v) in enumerate(simple):
                touch = (((pres >> k) & 1) == 1) & ((((reach >> u) | (reach >> v)) & 1) == 1)
                reach[touch] |= (1 << u) | (1 << v)
            if np.array_equal(old, reach):
                break
        ok = reach == (1 << N) - 1
        dm = dmask[ok]
        if len(dm) == 0:
            continue
        mult = np.zeros((len(dm), m), dtype=np.int64)
        for k in range(m):
            mult[:, k] = ((z >> k) & 1) + 2 * ((dm >> k) & 1)
        cross = mult @ D.T                                   # tours x tight
        assert (cross % 2 == 0).all() and (cross >= 2).all()
        a = 2 - cross // 2
        inside = (mult[:, :cap1] <= 1).all(axis=1)
        for row in np.unique(a, axis=0):
            cols_all.add(tuple(row))
        if inside.any():
            for row in np.unique(a[inside], axis=0):
                cols_in.add(tuple(row))
    out = {}
    for name, cols in (("inside 2x", cols_in), ("doubling allowed", cols_all)):
        A = np.array(sorted(cols), dtype=np.int64).T
        LB, UB, _, _ = certify_maxmin(A)
        out[name] = (LB, UB, A.shape[1])
        print(f"   {name:17s}: {A.shape[1]} distinct crossing vectors;  max-min value {LB}{'' if LB == UB else ' .. ' + str(UB)}"
              f"  =>  ratio {2 - LB}  [{'EXACT' if LB == UB else 'BRACKET'}]", flush=True)
    return out


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        p = ast.literal_eval(arg)
        print(f"CV graph N={len(p)}, partner tuple {p}: brute force over all f in {{0,1,2}}^E")
        run(p)
