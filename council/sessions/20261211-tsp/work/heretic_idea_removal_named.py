#!/usr/bin/env python3
"""ECR test on named graphs: line graphs of cubic graphs, envelope (4/3-gap) multigraphs."""
import sys, networkx as nx
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from heretic_idea_removal import removable_systems, lp_cover, is_4ec
def run(name, n, edges):
    edges = sorted(edges)
    ok = is_4ec(n, edges)
    Rs = removable_systems(n, edges)
    pa = lp_cover(len(edges), Rs)
    ps = [lp_cover(len(edges), Rs, designated=e) for e in range(len(edges))]
    ps = [-1 if p is None else p for p in ps]
    print(f"{name}: n={n} m={len(edges)} 4ec={ok} |R|={len(Rs)} p*={pa:.6f}  p*_e in [{min(ps):.6f},{max(ps):.6f}]", flush=True)
def line(G):
    L = nx.convert_node_labels_to_integers(nx.line_graph(G))
    return L.number_of_nodes(), [(min(u, v), max(u, v)) for u, v in L.edges()]
def envelope(k):
    # two triangles a0a1a2, b0b1b2 (single edges), joined by three doubled paths with k inner vertices each
    edges = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]; nxt = 6
    for i in range(3):
        prev = i
        for _ in range(k):
            edges += [(prev, nxt)] * 2; prev = nxt; nxt += 1
        edges += [(min(prev, 3 + i), max(prev, 3 + i))] * 2
    return nxt, [(min(u, v), max(u, v)) for u, v in edges]
run("L(K4)=octahedron", *line(nx.complete_graph(4)))
run("L(K33)", *line(nx.complete_bipartite_graph(3, 3)))
run("L(cube)", *line(nx.hypercube_graph(3)))
run("L(Petersen)", *line(nx.petersen_graph()))
for k in (0, 1, 2, 3):
    run(f"envelope k={k}", *envelope(k))
run("K5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)])
run("K44", 8, [(i, 4 + j) for i in range(4) for j in range(4)])
