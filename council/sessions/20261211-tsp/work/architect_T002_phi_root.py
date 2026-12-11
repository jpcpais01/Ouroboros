"""Rooted version of Phi (KKO's vertex-splitting trick).  Split the root r into u0=r and v0=n joined by a free edge
e0 (x=1, cost 0); every edge (w,r) becomes (w,u0),(w,v0) with x/2 each.  Trees: spanning trees of the split graph
that avoid e0 (n edges on n+1 vertices; merged back they are connected unicyclic spanning subgraphs through r).
Only cuts with u0,v0 on the same side constrain the join (the others are paid by e0 for free).
lambda_T(e) = min{ x(delta(S)) : S not separating u0,v0, e in delta(S), |T cap delta(S)| odd },  y_T(e)=x_e/lambda_T(e).
Phi_r(x) = min_mu max_{original e} ( E[#copies of e in T] + E[y_T(copies of e)] ) / x_e.     rho(x) <= Phi_r(x) <= 3/2.
"""
import sys
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from architect_T002_evencut_lp import trees, circulant

def phi_root(name, n, edges, x, r=0, quiet=False):
    E2, X2, orig = [], [], []
    for i, (u, v) in enumerate(edges):
        if r in (u, v):
            w = v if u == r else u
            E2 += [(w, r), (w, n)]; X2 += [x[i] / 2] * 2; orig += [i, i]
        else:
            E2.append((u, v)); X2.append(x[i]); orig.append(i)
    X2 = np.array(X2, float); m2 = len(E2); m = len(edges); N1 = n + 1
    M = np.zeros((m, m2)); M[orig, range(m2)] = 1
    cuts = []
    for mask in range(1, 2 ** N1 - 1):
        if (mask >> r) & 1 or (mask >> n) & 1: continue        # S contains neither copy of the root
        d = [i for i, (u, v) in enumerate(E2) if ((mask >> u) & 1) != ((mask >> v) & 1)]
        cuts.append((X2[d].sum(), np.array(d)))
    assert min(c for c, _ in cuts) > 2 - 1e-9
    cuts.sort(key=lambda t: t[0])
    cols = []
    for T in trees(N1, E2):
        ind = np.zeros(m2); ind[list(T)] = 1
        lam = np.full(m2, np.inf)
        for val, d in cuts:
            if int(ind[d].sum()) % 2 == 1: lam[d] = np.minimum(lam[d], val)
        cols.append((M @ (ind + X2 / lam)) / np.array(x, float))
    A = np.array(cols).T; N = A.shape[1]
    c = np.zeros(N + 1); c[-1] = 1
    res = linprog(c, A_ub=np.hstack([A, -np.ones((m, 1))]), b_ub=np.zeros(m), A_eq=np.hstack([np.ones((1, N)), [[0]]]),
                  b_eq=[1], bounds=[(0, None)] * N + [(None, None)], method='highs')
    if not quiet: print(f"{name:30s} n={n:2d} m={m:2d} rooted trees={N:6d}  Phi_r = {res.x[-1]:.4f}", flush=True)
    return res.x[-1]

def gap_example(L):
    """two triangles, three paths with L doubled edges each (half-integral form). vertex (i,j), i path, j=0..L."""
    idx = lambda i, j: i * (L + 1) + j
    E = [(idx(i, 0), idx(k, 0)) for i in range(3) for k in range(i + 1, 3)] + [(idx(i, L), idx(k, L)) for i in range(3) for k in range(i + 1, 3)]
    for i in range(3):
        for j in range(L): E += [(idx(i, j), idx(i, j + 1))] * 2
    return 3 * (L + 1), E

if __name__ == "__main__":
    h = lambda E: [0.5] * len(E)
    tests = [
        ("doubled C6 (x = Ham. cycle)", 6, [(i, (i + 1) % 6) for i in range(6)] * 2),
        ("doubled C8 (x = Ham. cycle)", 8, [(i, (i + 1) % 8) for i in range(8)] * 2),
        ("K5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)]),
        ("octahedron", 6, [(i, j) for i in range(6) for j in range(i + 1, 6) if j - i != 3]),
        ("C8(1,2)", 8, circulant(8, [1, 2])),
        ("K44", 8, [(i, 4 + j) for i in range(4) for j in range(4)]),
        ("worst random of seed 1", 8, [(0, 1), (0, 3), (0, 3), (0, 7), (1, 5), (1, 5), (1, 7), (2, 4), (2, 5), (2, 7), (2, 7), (3, 4), (3, 6), (4, 6), (4, 6), (5, 6)]),
    ]
    for name, n, E in tests: phi_root(name, n, E, h(E))
    for L in (1, 2):
        n, E = gap_example(L)
        for r in (0, 1) if L > 1 else (0,):
            phi_root(f"gap example L={L}, root {r}", n, E, h(E), r=r)
    P = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    phi_root("Petersen x=2/3", 10, P, [2 / 3] * 15)
    K33 = [(i, 3 + j) for i in range(3) for j in range(3)]
    phi_root("K33 x=2/3", 6, K33, [2 / 3] * 9)
    cube = [(i, i ^ b) for i in range(8) for b in (1, 2, 4) if i < i ^ b]
    phi_root("cube x=2/3", 8, cube, [2 / 3] * 12)
