"""ARCHITECT idea round: the 'even-cut tree' LP for half-integral points.
x = 1/2 on every edge of a 4-regular 4-edge-connected multigraph G.
For a spanning tree T, y_T(e) = 1/4 if e lies in some min cut (4 edges) crossed an odd number of times by T,
else 1/6.  (Feasible O_T-join point: non-min cuts have >= 6 edges.)
rho_2L(G) = min over distributions mu on spanning trees of max_e (P(e in T) + E y_T(e)) / (1/2).
Also reports the value for the uniform spanning tree distribution (not max-entropy unless G is edge-transitive).
"""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def cuts_of(n, edges):
    out = []
    for mask in range(1, 2 ** (n - 1)):          # S does not contain vertex n-1
        d = [i for i, (u, v) in enumerate(edges) if ((mask >> u) & 1) != ((mask >> v) & 1)]
        out.append((mask, d))
    return out

def trees(n, edges):
    m = len(edges)
    for sub in itertools.combinations(range(m), n - 1):
        p = list(range(n))
        def f(a):
            while p[a] != a:
                p[a] = p[p[a]]; a = p[a]
            return a
        ok = True
        for i in sub:
            a, b = f(edges[i][0]), f(edges[i][1])
            if a == b: ok = False; break
            p[a] = b
        if ok: yield sub

def analyse(name, n, edges):
    m = len(edges)
    deg = [0] * n
    for u, v in edges: deg[u] += 1; deg[v] += 1
    assert all(d == 4 for d in deg), deg
    cuts = cuts_of(n, edges)
    mc = min(len(d) for _, d in cuts)
    assert mc == 4, mc
    mincuts = [np.array(d) for _, d in cuts if len(d) == 4]
    nontriv = sum(1 for mask, d in cuts if len(d) == 4 and bin(mask).count('1') not in (1, n - 1))
    cols = []
    for T in trees(n, edges):
        ind = np.zeros(m); ind[list(T)] = 1
        flag = np.zeros(m)
        for d in mincuts:
            if int(ind[d].sum()) % 2 == 1: flag[d] = 1
        cols.append(2 * (ind + 1 / 6 + flag / 12))
    A = np.array(cols).T                      # m x N
    N = A.shape[1]
    uni = A.mean(axis=1).max()
    # LP: min rho, A mu - rho <= 0, sum mu = 1
    c = np.zeros(N + 1); c[-1] = 1
    Aub = np.hstack([A, -np.ones((m, 1))])
    Aeq = np.zeros((1, N + 1)); Aeq[0, :N] = 1
    r = linprog(c, A_ub=Aub, b_ub=np.zeros(m), A_eq=Aeq, b_eq=[1], bounds=[(0, None)] * N + [(None, None)], method='highs')
    mu = r.x[:N]
    z = (np.array([[1 if i in set(T) else 0 for i in range(m)] for T in []]) if False else None)
    print(f"{name:28s} n={n:2d} m={m:2d} trees={N:6d} proper 4-cuts={nontriv:3d}  uniform: {uni:.4f}   LP optimum rho_2L = {r.x[-1]:.4f}")
    return r.x[-1]

def circulant(n, js):
    E = []
    for i in range(n):
        for j in js:
            E.append((i, (i + j) % n))
    return E

if __name__ == "__main__":
    K5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    analyse("K5", 5, K5)
    octa = [(i, j) for i in range(6) for j in range(i + 1, 6) if j - i != 3]
    analyse("octahedron K222", 6, octa)
    analyse("C7(1,2)", 7, circulant(7, [1, 2]))
    analyse("C8(1,2)", 8, circulant(8, [1, 2]))
    analyse("C8(1,3)", 8, circulant(8, [1, 3]))
    K44 = [(i, 4 + j) for i in range(4) for j in range(4)]
    analyse("K44", 8, K44)
    # classic 4/3 example, half-integral form: two triangles a0a1a2, b0b1b2, three doubled a_i - b_i edges
    tri6 = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)] + [(i, i + 3) for i in range(3)] * 2
    analyse("prism, doubled rungs (n=6)", 6, tri6)
    # with one interior vertex per path: a_i = i, m_i = 3+i, b_i = 6+i
    tri9 = [(0, 1), (1, 2), (0, 2), (6, 7), (7, 8), (6, 8)] + [(i, i + 3) for i in range(3)] * 2 + [(i + 3, i + 6) for i in range(3)] * 2
    analyse("3-path gap example (n=9)", 9, tri9)
    # doubled cycle
    analyse("doubled C6", 6, [(i, (i + 1) % 6) for i in range(6)] * 2)
    # K4 with a doubled perfect matching: 4-regular? K4 deg 3 + 1 = 4
    analyse("K4 + doubled matching", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 1), (2, 3)])
    analyse("C9(1,2)", 9, circulant(9, [1, 2]))
    analyse("C10(1,2)", 10, circulant(10, [1, 2]))
    analyse("C10(1,3)", 10, circulant(10, [1, 3]))
