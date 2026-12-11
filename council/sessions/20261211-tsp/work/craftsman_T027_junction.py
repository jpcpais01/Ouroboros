"""CRAFTSMAN T027: the rigid 3-chain cut.  For a cubic core (2-factor at 1/2 + matching M at 1, chains long) and a union S
of half-cycles with exactly 3 leaving chains, contract S to ONE vertex s (a 'junction': three chains, no half-edge) and
compute rho_inf of the contracted core G/S (tours: connected Eulerian, every chain single or doubled; rows mult_f <= rho on
chains, 2 mult_h <= rho on half-edges).  At a junction exactly one chain is doubled, so rho_inf(G/S) >= 4/3, and
    rho_inf(G/S) <= 4/3 and rho_inf(G/Sbar) <= 4/3  ==>  rho_inf(G) <= 4/3      (gluing lemma, proven in the turn).
Question: is rho_inf(G/S) = 4/3 for every 3-chain cut of every core?   Exact (certify_minmax).
CORRECTION (same turn): the gluing needs more than the two values: the doubled chain must not be detached on both sides.
Sufficient: laws with F - s connected (the junction is not a cut vertex; VISIONARY's hierarchical condition).  Option 'hier'
computes the value with that filter:  python3 craftsman_T027_junction.py 6 8 10 hier"""
import sys, os, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
import networkx as nx
from craftsman_T016_rroot import check_subtour
from craftsman_T020_rhoinf import certify_minmax
from craftsman_T027_htr import all_tours, mult_matrix, connected_in
HIER = 'hier' in sys.argv
from craftsman_T027_corestar import cubic_graphs, perfect_matchings


def junction_value(N, M, C, S):
    """contract S (a set of vertices, union of half-cycles) to one vertex"""
    out = sorted(v for v in range(N) if v not in S); lab = {v: i for i, v in enumerate(out)}; s = len(out)
    ch = []; half = []
    for (a, b) in M:
        if a in S and b in S:
            continue
        ch.append((lab.get(a, s), lab.get(b, s)))
    for (a, b) in C:
        if a not in S and b not in S:
            half.append((lab[a], lab[b]))
    ch = [(min(e), max(e)) for e in ch]; half = [(min(e), max(e)) for e in half]
    if len(set(ch + half)) < len(ch + half):
        return None                                   # parallel edges after contraction: skipped
    edges = ch + half; n = s + 1
    O, D = all_tours(n, edges); A = mult_matrix(O, D, len(edges)).astype(np.int64)
    keep = (A[:, :len(ch)] >= 1).all(axis=1)
    if HIER:                                          # the junction s must not be a cut vertex of the tour
        keep &= connected_in(O | D, (1 << s) - 1, n, edges)
    A = A[keep]
    scale = np.array([1] * len(ch) + [2] * len(half), dtype=np.int64)
    LB, UB = certify_minmax(np.unique(A * scale[None, :], axis=0).T)[:2]
    assert LB == UB
    return UB


for N in [int(a) for a in sys.argv[1:] if a.isdigit()]:
    t0 = time.time(); tab = Counter(); ncuts = 0; ncores = 0; worst = []
    for gi, G in enumerate(cubic_graphs(N, 6000 if N <= 10 else 2500)):
        G = nx.convert_node_labels_to_integers(G); E = sorted((min(a, b), max(a, b)) for a, b in G.edges()); seen = []
        for M in perfect_matchings(G):
            C = [e for e in E if e not in M]; edges = list(M) + C
            comps = [set(c) for c in nx.connected_components(nx.Graph(C))]
            if len(comps) < 2 or not check_subtour(N, edges, [Fr(1)] * len(M) + [Fr(1, 2)] * len(C)):
                continue
            H = nx.Graph(); H.add_nodes_from(range(N))
            for e in E:
                H.add_edge(*e, w=(1 if e in M else 0))
            if any(nx.is_isomorphic(H, K, edge_match=lambda a, b: a['w'] == b['w']) for K in seen):
                continue
            seen.append(H); has = False
            for r in range(1, len(comps)):
                for sub in itertools.combinations(range(len(comps)), r):
                    S = set().union(*[comps[i] for i in sub])
                    if sum(1 for (a, b) in M if (a in S) != (b in S)) != 3:
                        continue
                    v = junction_value(N, M, C, S); ncuts += 1; has = True
                    tab[str(v)] += 1
                    if v is not None and v > Fr(4, 3):
                        worst.append((gi, M, sorted(S), str(v)))
            ncores += has
    print(f"{'HIERARCHICAL (F - s connected) ' if HIER else ''}N={N}: {ncores} cores with a 3-chain cut, {ncuts} (core, side S) pairs; rho_inf(G/S): {dict(tab)}; "
          f"above 4/3: {len(worst)} {worst[:4]} [{time.time()-t0:.0f}s]", flush=True)
