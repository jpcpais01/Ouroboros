#!/usr/bin/env python3
"""HERETIC opening idea: the SUBTRACTIVE view of half-integral TSP.

G = 4-regular 4-edge-connected multigraph (x_e = 1/2 per edge copy, c(x) = c(G)/2).
G itself is a tour (connected, Eulerian) of cost 2 c(x).  A "tour inside G" is G - R with
R an even subgraph (necessarily vertex-disjoint cycles, digons allowed) and G - R connected.
If a distribution over such R has P[f in R] >= p for all f, then E c(G-R) <= 2(1-p) c(x):
   p = 1/4 <-> 3/2,  p = 0.255 <-> 1.49,  p = 1/3 <-> 4/3.

We compute, for small G:
  (a) p*(G)     = max_distribution min_f P[f in R]
  (b) p*_e(G)   = same, but every R must contain the designated edge e and the min is over f != e
                  ("Eulerian Carr-Ravi": is it always exactly 1/3 ?)
Usage: python3 heretic_idea_removal.py NMAX SAMPLES_PER_N SEED
"""
import sys, random, itertools
import numpy as np
import networkx as nx
from scipy.optimize import linprog


def rand_multi(n, rng):
    """random 4-regular loopless multigraph, multiplicity <= 2 (n>=3), configuration model."""
    for _ in range(2000):
        stubs = [v for v in range(n) for _ in range(4)]
        rng.shuffle(stubs)
        edges = [(min(stubs[i], stubs[i + 1]), max(stubs[i], stubs[i + 1])) for i in range(0, 4 * n, 2)]
        if any(u == v for u, v in edges):
            continue
        cnt = {}
        for e in edges:
            cnt[e] = cnt.get(e, 0) + 1
        if n >= 3 and max(cnt.values()) > 2:
            continue
        return sorted(edges)
    return None


def is_4ec(n, edges):
    H = nx.Graph()
    H.add_nodes_from(range(n))
    for u, v in edges:
        if H.has_edge(u, v):
            H[u][v]['weight'] += 1
        else:
            H.add_edge(u, v, weight=1)
    if not nx.is_connected(H):
        return False
    cut, _ = nx.stoer_wagner(H)
    return cut >= 4


def canon_key(n, edges):
    H = nx.Graph()
    H.add_nodes_from(range(n))
    for u, v in edges:
        if H.has_edge(u, v):
            H[u][v]['m'] += 1
        else:
            H.add_edge(u, v, m=1)
    return nx.weisfeiler_lehman_graph_hash(H, edge_attr='m', iterations=4)


def removable_systems(n, edges):
    """all even subgraphs R (bitmask over edges) with G-R connected."""
    m = len(edges)
    # spanning tree + fundamental cycles
    parent = {0: (None, None)}
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i)); adj[v].append((u, i))
    order = [0]; tree = set()
    for u in order:
        for v, i in adj[u]:
            if v not in parent:
                parent[v] = (u, i); tree.add(i); order.append(v)
    def path_to_root(v):
        s = 0
        while parent[v][0] is not None:
            s ^= 1 << parent[v][1]; v = parent[v][0]
        return s
    basis = []
    for i, (u, v) in enumerate(edges):
        if i not in tree:
            basis.append((1 << i) ^ path_to_root(u) ^ path_to_root(v))
    out = []
    k = len(basis)
    cur = 0
    for g in range(1 << k):
        if g:
            # gray code step
            b = (g & -g).bit_length() - 1
            cur ^= basis[b]
        # connectivity of G - cur
        uf = list(range(n))
        def find(a):
            while uf[a] != a:
                uf[a] = uf[uf[a]]; a = uf[a]
            return a
        comps = n
        for i, (u, v) in enumerate(edges):
            if not (cur >> i) & 1:
                a, b2 = find(u), find(v)
                if a != b2:
                    uf[a] = b2; comps -= 1
        if comps == 1:
            out.append(cur)
    return out


def lp_cover(m, Rs, designated=None):
    """max p s.t. distribution over Rs (all containing designated if given), P[f in R] >= p for f != designated"""
    if designated is not None:
        Rs = [R for R in Rs if (R >> designated) & 1]
    if not Rs:
        return None
    rows = [f for f in range(m) if f != designated]
    A = np.zeros((len(rows), len(Rs) + 1))
    for j, R in enumerate(Rs):
        for r, f in enumerate(rows):
            if (R >> f) & 1:
                A[r, j] = -1.0
    A[:, -1] = 1.0
    c = np.zeros(len(Rs) + 1); c[-1] = -1.0
    Aeq = np.ones((1, len(Rs) + 1)); Aeq[0, -1] = 0
    res = linprog(c, A_ub=A, b_ub=np.zeros(len(rows)), A_eq=Aeq, b_eq=[1.0],
                  bounds=[(0, None)] * len(Rs) + [(None, None)], method='highs')
    return -res.fun if res.status == 0 else None


def main():
    nmax = int(sys.argv[1]); samples = int(sys.argv[2]); seed = int(sys.argv[3])
    rng = random.Random(seed)
    worst_a = (9, None); worst_b = (9, None); best_b = (-1, None)
    for n in range(3, nmax + 1):
        seen = set(); stats_a = []; stats_b = []
        for _ in range(samples):
            edges = rand_multi(n, rng)
            if edges is None or not is_4ec(n, edges):
                continue
            key = canon_key(n, edges)
            if key in seen:
                continue
            seen.add(key)
            m = len(edges)
            Rs = removable_systems(n, edges)
            pa = lp_cover(m, Rs)
            stats_a.append(pa)
            if pa < worst_a[0] - 1e-9:
                worst_a = (pa, (n, edges))
            done = set()
            for e in range(m):
                if edges[e] in done:
                    continue
                done.add(edges[e])
                pb = lp_cover(m, Rs, designated=e)
                pb = -1.0 if pb is None else pb
                stats_b.append(pb)
                if pb < worst_b[0] - 1e-9:
                    worst_b = (pb, (n, edges, edges[e]))
                if pb > best_b[0] + 1e-9:
                    best_b = (pb, (n, edges, edges[e]))
        if stats_a:
            print(f"n={n:2d} graphs={len(stats_a):4d}  (a) p* min={min(stats_a):.6f} max={max(stats_a):.6f}"
                  f"   (b) p*_e min={min(stats_b):.6f} max={max(stats_b):.6f}  #(G,e)={len(stats_b)}", flush=True)
    print("worst (a):", worst_a)
    print("worst (b):", worst_b)
    print("best  (b):", best_b)


if __name__ == '__main__':
    main()
