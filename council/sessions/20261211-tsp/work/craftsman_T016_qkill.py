"""CRAFTSMAN T016: Conjecture Q (q(G) >= 1/2, INTUITIONIST T012) is FALSE.  Exhaustive check of the hand proof.

Construction.  Gamma a 3-edge-connected cubic graph on t nodes; H = truncation of Gamma (every node -> triangle; 3t vertices);
M = the original edges of Gamma (a perfect matching of H), C = H - M = t triangles.
G(Gamma) = H with every M-edge DOUBLED and SUBDIVIDED once:  n = 3t + 3t/2 vertices, 4-regular, 4-edge-connected.

Reduction (proven in the turn).  Spanning trees T of G  <->  (spanning tree tau of H, a choice of one half for every M-edge
not in tau).  With H' = H - (tau cap C)   (all M-edges and the C-edges NOT in tau):
      #bridges of the cotree G - T  =  beta(tau) := #{C-bridges of H'} + sum over M-bridges m of H' of (1 + [m in tau]).
Uniform weights on the n vertex stars:  sum_v (t_v + beta_v) = 2(n-1) + 2 beta, hence
      q(G) <= 1/2 + (1 - min_tau beta(tau)) / (2n).
This script enumerates ALL spanning trees tau of H and computes min beta exactly; and cross-checks the reduction on
random spanning trees of G itself (bridges of the true cotree, networkx).
"""
import sys, itertools, random, time
from fractions import Fraction as Fr
import numpy as np
import networkx as nx

U = np.uint64


def popcount(a):
    a = a.astype(U); c = np.zeros(a.shape, dtype=np.int64)
    while True:
        if not (a != 0).any():
            return c
        c += (a & U(1)).astype(np.int64); a = a >> U(1)


def truncation(gamma_edges, t):
    """returns (nH, Cedges, Medges, tri) ; vertex (node i, incident edge slot) """
    inc = {i: [] for i in range(t)}
    for k, (a, b) in enumerate(gamma_edges):
        inc[a].append(k); inc[b].append(k)
    assert all(len(v) == 3 for v in inc.values())
    vid = {}
    for i in range(t):
        for k in inc[i]:
            vid[(i, k)] = len(vid)
    C = []; tri = []
    for i in range(t):
        vs = [vid[(i, k)] for k in inc[i]]
        tri.append(vs)
        C += [(vs[0], vs[1]), (vs[1], vs[2]), (vs[0], vs[2])]
    M = [(vid[(a, k)], vid[(b, k)]) for k, (a, b) in enumerate(gamma_edges)]
    return len(vid), C, M, tri


def reach(nv, edges, present, start, skip=None):
    r = np.full(len(present[0]), 1 << start, dtype=np.int64)
    while True:
        old = r.copy()
        for j, (a, b) in enumerate(edges):
            if j == skip:
                continue
            touch = present[j] & ((((r >> a) | (r >> b)) & 1) == 1)
            r[touch] |= (1 << a) | (1 << b)
        if np.array_equal(old, r):
            return r


def analyse(name, gamma_edges, t, rng):
    t0 = time.time()
    nH, C, M, tri = truncation(gamma_edges, t)
    nC, nM = len(C), len(M)
    edges = C + M                                              # bit j < nC: C-edge, bit nC + i: M-edge
    # ---- G itself, for the record
    n = nH + nM
    Gw = nx.Graph()
    for (a, b) in C:
        Gw.add_edge(a, b, weight=1)
    for i, (a, b) in enumerate(M):
        Gw.add_edge(a, nH + i, weight=2); Gw.add_edge(nH + i, b, weight=2)
    assert all(sum(d['weight'] for _, _, d in Gw.edges(v, data=True)) == 4 for v in Gw)
    lam = nx.stoer_wagner(Gw)[0]
    # ---- C-patterns X (forests in the triangles: at most 2 edges per triangle), as bitmasks over C
    per_tri = []
    for i in range(t):
        b = [1 << (3 * i), 1 << (3 * i + 1), 1 << (3 * i + 2)]
        per_tri.append([0, b[0], b[1], b[2], b[0] | b[1], b[0] | b[2], b[1] | b[2]])
    X = np.array([0], dtype=np.int64)
    for opts in per_tri:
        X = (X[:, None] | np.array(opts, dtype=np.int64)[None, :]).ravel()
    # ---- bridges of H' = H - X for every pattern
    present = [((X >> j) & 1) == 0 for j in range(nC)] + [np.ones(len(X), dtype=bool)] * nM
    cb = np.zeros(len(X), dtype=np.int64); mb = np.zeros(len(X), dtype=np.int64)
    for j, (a, b) in enumerate(edges):
        sel = np.nonzero(present[j])[0]
        r = reach(nH, edges, [p[sel] for p in present], a, skip=j)
        isb = ((r >> b) & 1) == 0
        if j < nC:
            cb[sel[isb]] += 1
        else:
            mb[sel[isb]] |= 1 << (j - nC)
    # ---- all spanning trees tau = X u Y, Y subset of M with |Y| = nH - 1 - |X|
    sizeX = popcount(X)
    best = None; ntrees = 0; hist = {}
    for s in range(nM + 1):
        Ys = np.array([sum(1 << i for i in c) for c in itertools.combinations(range(nM), s)], dtype=np.int64)
        xi = np.nonzero(sizeX == nH - 1 - s)[0]
        if len(xi) == 0 or len(Ys) == 0:
            continue
        XX = np.repeat(xi, len(Ys)); YY = np.tile(Ys, len(xi))
        pres = [((X[XX] >> j) & 1) == 1 for j in range(nC)] + [((YY >> i) & 1) == 1 for i in range(nM)]
        r = reach(nH, edges, pres, 0)
        ok = r == (1 << nH) - 1
        XX, YY = XX[ok], YY[ok]
        ntrees += len(XX)
        beta = cb[XX] + popcount(mb[XX]) + popcount(mb[XX] & YY)
        for v, c in zip(*np.unique(beta, return_counts=True)):
            hist[int(v)] = hist.get(int(v), 0) + int(c)
        if len(beta):
            k = int(beta.argmin())
            if best is None or beta[k] < best[0]:
                best = (int(beta[k]), int(X[XX[k]]), int(YY[k]))
    bmin = best[0]
    bound = Fr(1, 2) + Fr(1 - bmin, 2 * n)
    print(f"{name}: H has {nH} vertices ({t} triangles), G has n = {n} vertices, 4-regular, edge connectivity {lam}")
    print(f"   spanning trees of H: {ntrees};  beta histogram (number of cotree bridges): {dict(sorted(hist.items()))}")
    print(f"   min beta = {bmin}   =>   q(G) <= 1/2 + (1 - {bmin})/(2*{n}) = {bound} = {float(bound):.5f}"
          f"   {'<  1/2 : CONJECTURE Q FAILS' if bound < Fr(1,2) else '(no contradiction with Q)'}   [{time.time()-t0:.0f}s]")
    # ---- cross-check of the reduction on G itself: random spanning trees, bridges of the real cotree
    MG = nx.MultiGraph()
    for (a, b) in C:
        MG.add_edge(a, b)
    for i, (a, b) in enumerate(M):
        for _ in range(2):
            MG.add_edge(a, nH + i); MG.add_edge(nH + i, b)
    lo = 10**9; agree = 0; trials = 3000
    for _ in range(trials):
        W = nx.Graph()
        for (a, b) in set((min(a, b), max(a, b)) for a, b, _ in MG.edges(keys=True)):
            W.add_edge(a, b, weight=rng.random())
        Tt = set((min(a, b), max(a, b)) for a, b in nx.minimum_spanning_tree(W).edges())
        K = nx.MultiGraph(); K.add_nodes_from(MG.nodes())
        used = set()
        for a, b, k in MG.edges(keys=True):
            e = (min(a, b), max(a, b))
            if e in Tt and e not in used:
                used.add(e); continue
            K.add_edge(a, b)
        simpleK = nx.Graph(K)
        bt = sum(1 for (a, b) in nx.bridges(simpleK) if K.number_of_edges(a, b) == 1)
        # reduced formula
        tauC = sum(1 << j for j, (a, b) in enumerate(C) if (min(a, b), max(a, b)) in Tt)
        tauM = sum(1 << i for i, (a, b) in enumerate(M) if (min(a, nH + i), max(a, nH + i)) in Tt and (min(b, nH + i), max(b, nH + i)) in Tt)
        ix = int(np.nonzero(X == tauC)[0][0])
        br = int(cb[ix]) + bin(int(mb[ix])).count('1') + bin(int(mb[ix]) & tauM).count('1')
        agree += (bt == br); lo = min(lo, bt)
    print(f"   cross-check on G: {trials} random spanning trees of G, direct bridge count == reduced formula in {agree}/{trials}; min direct beta seen = {lo}")


if __name__ == '__main__':
    rng = random.Random(16)
    K4 = list(itertools.combinations(range(4), 2))
    prism = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
    K33 = [(i, 3 + j) for i in range(3) for j in range(3)]
    analyse("Gamma = K4 (truncated tetrahedron)", K4, 4, rng)
    analyse("Gamma = prism", prism, 6, rng)
    analyse("Gamma = K33", K33, 6, rng)
