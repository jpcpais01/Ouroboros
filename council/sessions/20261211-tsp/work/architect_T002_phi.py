"""Phi(x) = min over distributions mu on spanning trees of max_e ( P(e in T)/x_e + E[1/lambda_T(e)] ),
lambda_T(e) = min{ x(delta(S)) : e in delta(S), |T cap delta(S)| odd }   (y_T(e)=x_e/lambda_T(e) is a feasible
O_T-join point for every T, so rho(x) <= Phi(x) <= 3/2).  General weighted x (edges with x_e, parallel edges allowed).
Brute force: all cuts, all trees.  Half-integral examples from architect_T002_evencut_lp.py with x=1/2."""
import sys, itertools
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from architect_T002_evencut_lp import cuts_of, trees, circulant

def phi(name, n, edges, x):
    m = len(edges); x = np.array(x, float)
    cuts = [(x[d].sum(), np.array(d)) for _, d in cuts_of(n, edges)]
    assert min(c for c, _ in cuts) > 2 - 1e-9
    cuts.sort(key=lambda t: t[0])
    cols = []
    for T in trees(n, edges):
        ind = np.zeros(m); ind[list(T)] = 1
        lam = np.full(m, np.inf)
        for val, d in cuts:
            if int(ind[d].sum()) % 2 == 1:
                lam[d] = np.minimum(lam[d], val)
        cols.append(ind / x + 1 / lam)
    A = np.array(cols).T; N = A.shape[1]
    c = np.zeros(N + 1); c[-1] = 1
    Aub = np.hstack([A, -np.ones((m, 1))])
    Aeq = np.zeros((1, N + 1)); Aeq[0, :N] = 1
    r = linprog(c, A_ub=Aub, b_ub=np.zeros(m), A_eq=Aeq, b_eq=[1], bounds=[(0, None)] * N + [(None, None)], method='highs')
    print(f"{name:28s} n={n:2d} m={m:2d} trees={N:6d}  Phi = {r.x[-1]:.4f}")
    return r.x[-1]

if __name__ == "__main__":
    h = lambda E: [0.5] * len(E)
    for name, n, E in [
        ("K5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)]),
        ("octahedron", 6, [(i, j) for i in range(6) for j in range(i + 1, 6) if j - i != 3]),
        ("C8(1,2)", 8, circulant(8, [1, 2])),
        ("K44", 8, [(i, 4 + j) for i in range(4) for j in range(4)]),
        ("prism, doubled rungs (n=6)", 6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)] + [(i, i + 3) for i in range(3)] * 2),
        ("3-path gap example (n=9)", 9, [(0, 1), (1, 2), (0, 2), (6, 7), (7, 8), (6, 8)] + [(i, i + 3) for i in range(3)] * 2 + [(i + 3, i + 6) for i in range(3)] * 2),
        ("worst random of seed 1", 8, [(0, 1), (0, 3), (0, 3), (0, 7), (1, 5), (1, 5), (1, 7), (2, 4), (2, 5), (2, 7), (2, 7), (3, 4), (3, 6), (4, 6), (4, 6), (5, 6)]),
    ]:
        phi(name, n, E, h(E))
    # non-half-integral: the same 3-path example as a simple graph with x=1 on path edges
    E = [(0, 1), (1, 2), (0, 2), (6, 7), (7, 8), (6, 8)] + [(i, i + 3) for i in range(3)] + [(i + 3, i + 6) for i in range(3)]
    phi("3-path, x=1 edges (n=9)", 9, E, [0.5] * 6 + [1.0] * 6)
    # Petersen graph with x=2/3 (cubic 3-edge-connected point)
    P = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    phi("Petersen x=2/3", 10, P, [2 / 3] * 15)
    K33 = [(i, 3 + j) for i in range(3) for j in range(3)]
    phi("K33 x=2/3", 6, K33, [2 / 3] * 9)
    prism = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
    phi("prism x=2/3", 6, prism, [2 / 3] * 9)
    cube = [(i, i ^ b) for i in range(8) for b in (1, 2, 4) if i < i ^ b]
    phi("cube x=2/3", 8, cube, [2 / 3] * 12)
