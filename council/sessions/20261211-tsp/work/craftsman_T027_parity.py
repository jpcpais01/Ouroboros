"""CRAFTSMAN T027: the PARITY value of a compactified cubic core (2-factor C at 1/2 + perfect matching M at 1, chains long).
rho_par := min rho such that rho x dominates a law on spanning EULERIAN multigraphs (connectivity dropped) in which every
chain is single or doubled.  Columns: O in the cycle space; mult 1 on O, 2 on M - O, 0 on C - O.
Claim (Parity Theorem, proven in the turn): rho_par = 1 + 1/k, k = smallest odd number of chains leaving a union of
half-cycles (rho_par = 1 if there is none).  Here: exact check (certify_minmax) on all cubic cores N <= 10 and N = 12."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
import networkx as nx
from craftsman_T016_rroot import check_subtour
from craftsman_T020_rhoinf import even_subgraphs, certify_minmax
from craftsman_T027_corestar import cubic_graphs, perfect_matchings, kodd
for N in [int(a) for a in sys.argv[1:]]:
    t0 = time.time(); tab = Counter(); bad = 0; nc = 0
    for G in cubic_graphs(N, 6000 if N <= 10 else 3000):
        G = nx.convert_node_labels_to_integers(G); E = sorted((min(a, b), max(a, b)) for a, b in G.edges()); seen = []
        for M in perfect_matchings(G):
            C = [e for e in E if e not in M]; edges = list(M) + C; nM = len(M)
            if not check_subtour(N, edges, [Fr(1)] * nM + [Fr(1, 2)] * len(C)):
                continue
            H = nx.Graph(); H.add_nodes_from(range(N))
            for e in E:
                H.add_edge(*e, w=(1 if e in M else 0))
            if any(nx.is_isomorphic(H, K, edge_match=lambda a, b: a['w'] == b['w']) for K in seen):
                continue
            seen.append(H); nc += 1
            k, ctype = kodd(N, M, C)
            cols = []
            for O in even_subgraphs(N, edges):
                cols.append([(1 if (O >> i) & 1 else 2) if i < nM else (2 if (O >> i) & 1 else 0) for i in range(len(edges))])
            LB, UB = certify_minmax(np.unique(np.array(cols, dtype=np.int64), axis=0).T)[:2]
            pred = 1 + Fr(1, k) if k else Fr(1)
            ok = (LB == UB == pred); bad += (not ok); tab[(k, str(UB))] += 1
    print(f"N={N}: {nc} cores; (k_odd, rho_par): count = {dict(sorted(tab.items(), key=lambda t: (t[0][0] or 99)))}; "
          f"cores where rho_par != 1 + 1/k: {bad} [{time.time()-t0:.0f}s]", flush=True)
