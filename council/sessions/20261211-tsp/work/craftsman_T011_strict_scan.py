"""CRAFTSMAN T011: scan the CV class C+2M on N vertices for points where tours inside 2x LOSE against doubling:
for each dihedral class, exact p*(2x); if the removal-dual cut metric does not already certify rho_T = 2-p*,
run the exact column generation (craftsman_T011_rhoT_cg.rhoT).  Also reports whether x is a vertex of the subtour
polytope (rank of the tight-cut matrix on the support = number of support edges; exact, via sympy rank).
Usage: python3 craftsman_T011_strict_scan.py N
"""
import sys, time
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
import sympy
from craftsman_T011_core import pstar, rhoT_lower
from craftsman_T011_cv_hunt import matchings, canon, graph
from craftsman_T011_rhoT_cg import rhoT


def is_vertex(N, p):
    simple = [(i, i + 1) for i in range(N - 1)] + [(0, N - 1)] + [(i, p[i]) for i in range(N) if p[i] > i]
    xval = [1] * N + [2] * (len(simple) - N)        # 2x
    rows = []
    for S in range(1, 1 << (N - 1)):
        r = [((S >> u) ^ (S >> v)) & 1 for (u, v) in simple]
        if sum(a * b for a, b in zip(r, xval)) == 4:
            rows.append(r)
    return sympy.Matrix(rows).rank() == len(simple)


if __name__ == '__main__':
    N = int(sys.argv[1]); t0 = time.time()
    classes = sorted(set(canon(p, N) for p in matchings(N)))
    n4 = 0; strict = []; gaps = Counter(); worst_rho = None
    for p in classes:
        E = graph(p, N)
        r = pstar(N, E, want=True)
        if r is None:
            continue
        n4 += 1
        LB, UB, S, em, R, wc = r
        assert LB == UB
        lo = rhoT_lower(N, E, S, em, wc)
        rho = 2 - LB
        if lo != 2 - LB:
            pst, rho, it, added = rhoT(N, E, verbose=False)
            assert not isinstance(rho, tuple)
            if rho != 2 - LB:
                strict.append((p, LB, rho, is_vertex(N, p)))
        gaps[rho] += 1
        if worst_rho is None or rho > worst_rho[0]:
            worst_rho = (rho, p)
    print(f"N={N}: {n4} four-edge-connected classes; rho_T(x) certified exactly for all of them  [{time.time()-t0:.0f}s]")
    print(f"   max rho_T = {worst_rho[0]} at {worst_rho[1]}")
    print("   histogram of rho_T:", ", ".join(f"{k}: {v}" for k, v in sorted(gaps.items())))
    print(f"   points with rho_T(x) < 2 - p*(2x)  (doubling a half-edge strictly helps): {len(strict)}")
    for p, LB, rho, vert in strict:
        print(f"      {p}: 2-p* = {2-LB}, rho_T = {rho}, loss = {2-LB-rho} = {float(2-LB-rho):.5f}, x is a vertex of the subtour polytope: {vert}")
