#!/usr/bin/env python3
"""SCHOLAR T027: 'connected Naddef-Pulleyblank' test (Conjecture CNP).
Core: simple cubic graph G, perfect matching M (x=1), F=G-M (x=1/2), x a subtour point.
SWvZ Thm 3.2 / Boyd-Carr: N perfect matching of G; keep G-N once, double N∩M, omit N∩F.
That multigraph is a TOUR iff G-(N∩F) is connected.  CNP: the all-1/3 vector is a convex
combination of such 'connected' perfect matchings N.  CNP => rho_inf(core) <= 4/3 with a
law of marginals exactly (4/3)x, no 1/2-edge doubled, each 1-path single w.p. 2/3.
Float LP (HiGHS via scipy); t = min max-marginal over laws on connected N (CNP <=> t=1/3).
usage: scholar_T027_cnp.py NMAX SAMPLES
"""
import sys, itertools, random
import networkx as nx
import numpy as np
from scipy.optimize import linprog

def perfect_matchings(G):
    nodes = sorted(G.nodes())
    res = []
    def rec(free, cur):
        if not free:
            res.append(frozenset(cur)); return
        v = min(free)
        for w in G[v]:
            if w in free:
                rec(free - {v, w}, cur + [frozenset((v, w))])
    rec(frozenset(nodes), [])
    return res

def is_subtour(G, M):
    H = nx.Graph()
    for u, v in G.edges():
        H.add_edge(u, v, weight=2 if frozenset((u, v)) in M else 1)  # weights doubled
    val, _ = nx.stoer_wagner(H)
    return val >= 4

def connected_after(G, N, M):
    H = nx.Graph(); H.add_nodes_from(G.nodes())
    for u, v in G.edges():
        e = frozenset((u, v))
        if e in N and e not in M:
            continue
        H.add_edge(u, v)
    return nx.is_connected(H)

def proper4(G, M):
    """is there an M-closed S (>=2 M-edges on each side) whose boundary is exactly 4 F-edges?"""
    Ml = [tuple(e) for e in M]; k = len(Ml)
    for r in range(2, k - 1):
        for comb in itertools.combinations(range(k), r):
            if 0 not in comb and r * 2 > k: continue
            S = set()
            for i in comb: S.update(Ml[i])
            if sum(1 for u, v in G.edges() if (u in S) != (v in S)) == 4: return True
    return False

def test_core(G, M, pms):
    edges = [frozenset(e) for e in G.edges()]
    good = [N for N in pms if connected_after(G, N, M)]
    if not good:
        return None, 0, len(pms)
    # min t: sum_N p_N [e in N] <= t for all e, sum p = 1
    nv = len(good)
    c = np.zeros(nv + 1); c[-1] = 1
    A = np.zeros((len(edges), nv + 1)); 
    for i, e in enumerate(edges):
        for j, N in enumerate(good):
            if e in N: A[i, j] = 1
        A[i, -1] = -1
    Aeq = np.ones((1, nv + 1)); Aeq[0, -1] = 0
    r = linprog(c, A_ub=A, b_ub=np.zeros(len(edges)), A_eq=Aeq, b_eq=[1], bounds=[(0, None)] * (nv + 1), method='highs')
    return r.fun, len(good), len(pms)

def cubic_graphs(n, samples, rng):
    seen = []
    for _ in range(samples):
        G = nx.random_regular_graph(3, n, seed=rng.randrange(10**9))
        if not nx.is_connected(G) or nx.edge_connectivity(G) < 2: continue
        h = nx.weisfeiler_lehman_graph_hash(G, iterations=4)
        if any(h == h2 and nx.is_isomorphic(G, G2) for h2, G2 in seen): continue
        seen.append((h, G))
    return [G for _, G in seen]

def main():
    nmax = int(sys.argv[1]); samples = int(sys.argv[2]); rng = random.Random(27)
    named = {'petersen': nx.petersen_graph(), 'cube': nx.hypercube_graph(3), 'K33': nx.complete_bipartite_graph(3, 3),
             'prism': nx.circular_ladder_graph(3), 'K4': nx.complete_graph(4), 'heawood': nx.heawood_graph(),
             'trunc_tetra': nx.truncated_tetrahedron_graph(), 'dodecahedron': nx.dodecahedral_graph()}
    worst = 0; total = 0; bad = []
    def run(name, G):
        nonlocal worst, total
        G = nx.convert_node_labels_to_integers(G)
        pms = perfect_matchings(G)
        vals = {}
        for M in pms:
            if not is_subtour(G, M): continue
            t, g, a = test_core(G, M, pms)
            total += 1
            key = (proper4(G, M), None if t is None else round(t, 6))
            vals[key] = vals.get(key, 0) + 1
            if t is None or t > 1/3 + 1e-7:
                bad.append((name, sorted(tuple(sorted(e)) for e in G.edges()), sorted(tuple(sorted(e)) for e in M), t, g, a))
        print(name, 'n=%d' % G.number_of_nodes(), '#PM=%d' % len(pms), 'cores(M subtour-feasible) by t:', vals, flush=True)
    for k, G in named.items():
        if G.number_of_nodes() <= max(nmax, 20): run(k, G)
    for n in range(6, nmax + 1, 2):
        gs = cubic_graphs(n, samples, rng)
        print('--- n=%d: %d bridgeless cubic graphs sampled (non-isomorphic)' % (n, len(gs)), flush=True)
        agg = {}
        for i, G in enumerate(gs):
            pms = perfect_matchings(G)
            for M in pms:
                if not is_subtour(G, M): continue
                t, g, a = test_core(G, M, pms)
                total += 1
                key = (proper4(G, M), None if t is None else round(t, 6))
                agg[key] = agg.get(key, 0) + 1
                if t is None or t > 1/3 + 1e-7:
                    bad.append(('n%d_g%d' % (n, i), sorted(tuple(sorted(e)) for e in G.edges()), sorted(tuple(sorted(e)) for e in M), t, g, a))
        print('   cores by t:', agg, flush=True)
    print('TOTAL cores', total, 'violations of CNP (t > 1/3):', len(bad))
    for b in bad[:12]: print('  BAD', b)
main()
