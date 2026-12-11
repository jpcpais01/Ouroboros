"""CRAFTSMAN T020: exact q_J and q_B of the SCHOLAR (T016, Lemma J / Conjecture SJ(p)).

G 4-regular 4-edge-connected, T a spanning tree, K = G - T (multigraph).  Blocks B of K with cycle rank d_B >= 1 get
m_B = 2^(d_B-1)/(2^d_B - 1)  (1, 2/3, 4/7, 8/15, ...), bridges get 0.
   q_B(G) = max over laws on spanning trees of  min over 4-cuts S of  (1/2) E sum_{f in delta(S) cap K} m_{B(f)}
   q_J(G) = the same restricted to trees with CONNECTED cotree, every non-bridge edge of K with weight 2/3.
All spanning trees of the simple graph are enumerated (a tree uses one copy of a doubled edge).  Float LP, then exact
certificate (rational primal and dual, integers scaled by Lc = lcm(2^d - 1, d <= 8)); LB == UB proves the value.
SJ(2/3) asks q_B >= 2/3 for every G;  q_B <= 1/2 anywhere would kill the line.
Usage: python3 craftsman_T020_qB.py cv N [pmax]   |   env nmax   |   tetra
"""
import sys, time, itertools
from fractions import Fraction as Fr
from math import gcd
from collections import Counter
import numpy as np
import networkx as nx
from scipy.optimize import linprog
from craftsman_T011_core import envelope, pstar
from craftsman_T011_cv_hunt import matchings, canon, graph
from craftsman_T016_q import simple, four_cuts, spanning_trees, trunc_tetra

U = np.uint64
Lc = 1
for d in range(1, 9):
    Lc = Lc * (2 ** d - 1) // gcd(Lc, 2 ** d - 1)


def certify(A, D=(60, 1000, 10**5, 10**7, 10**9)):
    """max over laws of min_i (A mu)_i, A integer (scaled by Lc)."""
    r, k = A.shape
    Af = A.astype(float) / Lc
    Aub = np.hstack([-Af, np.ones((r, 1))]); Aeq = np.hstack([np.ones((1, k)), np.zeros((1, 1))])
    c = np.zeros(k + 1); c[-1] = -1
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(r), A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * k + [(None, None)], method='highs-ds')
    assert res.status == 0
    mu = np.clip(res.x[:k], 0, None); w = np.clip(-res.ineqlin.marginals, 0, None); Ao = A.astype(object); best = None
    for d in D:
        muF = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in mu]; s = sum(muF); L = 1
        for f in muF:
            L = L * f.denominator // gcd(L, f.denominator)
        LB = Fr(int(min(Ao @ np.array([int(f * L) for f in muF], dtype=object))), int(s * L) * Lc)
        wF = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in w]; sw = sum(wF); Lw = 1
        for f in wF:
            Lw = Lw * f.denominator // gcd(Lw, f.denominator)
        UB = Fr(int(max(np.array([int(f * Lw) for f in wF], dtype=object) @ Ao)), int(sw * Lw) * Lc)
        if best is None or UB - LB < best[1] - best[0]:
            best = (LB, UB)
        if LB == UB:
            break
    return best


def qJB(n, E):
    SE, mult = simple(E); ms = len(SE)
    S, em = four_cuts(n, SE, mult)
    T = spanning_trees(n, SE)
    cutbits = np.array([[(int(e) >> k) & 1 for k in range(ms)] for e in em], dtype=np.int64)       # cuts x simple edges
    colsB = []; colsJ = []
    for t in T:
        t = int(t)
        cop = [mult[k] - ((t >> k) & 1) for k in range(ms)]
        Ks = nx.Graph(); Ks.add_nodes_from(range(n))
        for k, (u, v) in enumerate(SE):
            if cop[k]:
                Ks.add_edge(u, v, k=k)
        coefB = np.zeros(ms, dtype=np.int64); coefJ = np.zeros(ms, dtype=np.int64)
        for comp in nx.biconnected_component_edges(Ks):
            ks = [Ks[u][v]['k'] for u, v in comp]
            vs = set(x for e in comp for x in e)
            d = sum(cop[k] for k in ks) - len(vs) + 1
            if d >= 1:
                mB = Lc * 2 ** (d - 1) // (2 ** d - 1)
                for k in ks:
                    coefB[k] = cop[k] * mB; coefJ[k] = cop[k] * (2 * Lc // 3)
        colsB.append(coefB)
        if nx.is_connected(Ks):
            colsJ.append(coefJ)
    AB = np.unique(cutbits @ np.array(colsB).T, axis=1)
    lb, ub = certify(AB); qB = (lb / 2, ub / 2)
    if colsJ:
        AJ = np.unique(cutbits @ np.array(colsJ).T, axis=1); lj, uj = certify(AJ); qJ = (lj / 2, uj / 2)
    else:
        qJ = None
    return qB, qJ, len(T), len(colsJ)


def f(br):
    return "none" if br is None else (str(br[0]) if br[0] == br[1] else f"[{br[0]}, {br[1]}]")


if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'env':
        nmax = int(sys.argv[2])
        for a in range(0, nmax):
            for b in range(a, nmax):
                for c in range(b, nmax):
                    if 6 + a + b + c > nmax:
                        continue
                    n, E = envelope(a, b, c); qB, qJ, nt, nj = qJB(n, E); ps = pstar(n, E)
                    print(f"E({a},{b},{c}) n={n}: trees {nt} (connected cotree {nj});  q_J = {f(qJ)}   q_B = {f(qB)}   p* = {ps[0]}"
                          f"   q_B >= 2/3: {qB[0] >= Fr(2, 3)}  [{time.time()-t0:.0f}s]", flush=True)
    elif sys.argv[1] == 'tetra':
        for sub in ((0,) * 6, (1,) * 6):
            n, E = trunc_tetra(sub)
            if n > 14:
                print(f"truncated tetrahedron, sub {sub}: n = {n}: too many trees for this script"); continue
            qB, qJ, nt, nj = qJB(n, E); ps = pstar(n, E)
            print(f"truncated tetrahedron, M doubled, sub {sub}, n={n}: trees {nt} ({nj});  q_J = {f(qJ)}  q_B = {f(qB)}  p* = {ps[0]}", flush=True)
    else:
        N = int(sys.argv[2]); pmax = Fr(sys.argv[3]) if len(sys.argv) > 3 else Fr(2)
        cl = sorted(set(canon(p, N) for p in matchings(N)))
        histB = Counter(); histJ = Counter(); joint = Counter(); worst = None; nb = 0; done = 0
        for p in cl:
            E = graph(p, N); ps = pstar(N, E)
            if ps is None or ps[0] > pmax:
                continue
            qB, qJ, nt, nj = qJB(N, E); done += 1
            nb += qB[0] != qB[1] or (qJ is not None and qJ[0] != qJ[1])
            histB[qB[0]] += 1; histJ[qJ[0] if qJ else None] += 1; joint[(ps[0], qB[0])] += 1
            if worst is None or qB[0] < worst[0]:
                worst = (qB[0], p, ps[0], qJ)
            if qB[0] < Fr(2, 3):
                print(f"   q_B < 2/3 : {p}  q_B = {f(qB)}  q_J = {f(qJ)}  p* = {ps[0]}", flush=True)
            if done % 20 == 0:
                print(f"   .. {done} done [{time.time()-t0:.0f}s] min q_B so far {worst[0]}", flush=True)
        print(f"N={N} (p* <= {pmax}): {done} graphs; uncertified: {nb};  min q_B = {worst[0]} at {worst[1]} (p* = {worst[2]}, q_J = {f(worst[3])})")
        print("   histogram q_B:", ", ".join(f"{k}: {v}" for k, v in sorted(histB.items())))
        print("   histogram q_J:", ", ".join(f"{k}: {v}" for k, v in sorted(histJ.items(), key=lambda t: (t[0] is None, t[0] or 0))))
        print("   joint (p*, q_B):", ", ".join(f"({a}, {b}): {v}" for (a, b), v in sorted(joint.items())))
        print(f"   total time {time.time()-t0:.0f}s", flush=True)
