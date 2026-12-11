"""ARCHITECT T027. Matching-law test for cubic cores H = F + M (x = 1 on perfect matching M, 1/2 on 2-factor F).
For a perfect matching N of H put F_N = (M\\N once) + (M∩N twice) + (F\\N once).  F_N is Eulerian; it is a tour iff
H - (N∩F) is connected ("N is good").  If some law on good N has all edge marginals 1/3, then E F_N = (4/3) x and no
1-edge is ever omitted, so rho_inf <= 4/3 (Theorem M).
Tests per core: (a) 'no bad cut': every perfect matching is good; (b) LP: does a law on good N with marginals 1/3 exist?
Exact check of (b): LP solved in floats, then residual reported (not a certificate)."""
import itertools, sys, random
import networkx as nx
import numpy as np
from scipy.optimize import linprog

def perfect_matchings(n, adj_edges):
    # adj_edges: list of (u,v) with index; returns list of frozenset of edge indices
    inc = {v: [] for v in range(n)}
    for i,(u,v) in enumerate(adj_edges):
        inc[u].append(i); inc[v].append(i)
    res = []
    def rec(used, cur):
        v = next((w for w in range(n) if w not in used), None)
        if v is None:
            res.append(frozenset(cur)); return
        for i in inc[v]:
            a,b = adj_edges[i]; o = b if a==v else a
            if o not in used:
                rec(used|{a,b}, cur+[i])
    rec(frozenset(), [])
    return res

def test_core(n, edges, Fset):
    """edges: list of (u,v); Fset: set of indices of half-edges. returns (num PM, num good, lawexists, slack)"""
    pms = perfect_matchings(n, edges)
    good = []
    for N in pms:
        G = nx.Graph(); G.add_nodes_from(range(n))
        for i,(u,v) in enumerate(edges):
            if not (i in N and i in Fset): G.add_edge(u,v)
        if nx.is_connected(G): good.append(N)
    if not good: return len(pms), 0, False
    A = np.zeros((len(edges), len(good)))
    for j,N in enumerate(good):
        for i in N: A[i,j] = 1
    r = linprog(np.zeros(len(good)), A_eq=A, b_eq=np.full(len(edges),1/3), bounds=(0,None), method='highs')
    return len(pms), len(good), r.status==0

def three_ec(n, edges):
    G = nx.MultiGraph(); G.add_nodes_from(range(n)); G.add_edges_from(edges)
    if not nx.is_connected(G): return False
    return nx.edge_connectivity(nx.Graph(G)) >= 3 and len(set(map(frozenset,edges)))==len(edges)

def chord_matchings(N):
    def rec(rem):
        if not rem: yield []; return
        a = rem[0]
        for b in rem[1:]:
            if (b-a) % N in (1, N-1): continue
            rest = [v for v in rem if v not in (a,b)]
            for m in rec(rest): yield [(a,b)]+m
    yield from rec(list(range(N)))

def canon(N, M):
    best = None
    for r in range(N):
        for s in (1,-1):
            t = tuple(sorted(tuple(sorted(((s*a+r)%N, (s*b+r)%N))) for a,b in M))
            if best is None or t < best: best = t
    return best

print("== C+2M cores (Hamiltonian half-cycle) ==")
for N in (6,8,10,12):
    seen=set(); tot=0; allgood=0; law=0; fails=[]
    for M in chord_matchings(N):
        c = canon(N,M)
        if c in seen: continue
        seen.add(c)
        edges = [(i,(i+1)%N) for i in range(N)] + list(c)
        if not three_ec(N, edges): continue
        tot+=1
        npm, ng, ok = test_core(N, edges, set(range(N)))
        allgood += (npm==ng); law += ok
        if not ok: fails.append((c,npm,ng))
    print(f"N={N}: cores {tot}, every PM good: {allgood}, good 1/3-law exists: {law}, fails: {len(fails)}")
    for f in fails[:6]: print("   fail", f)

print("== cubic 3-edge-connected graphs, every perfect matching M as the 1-edges ==")
random.seed(1)
def run_graph(name, G):
    n = G.number_of_nodes(); G = nx.convert_node_labels_to_integers(G)
    edges = list(G.edges())
    if nx.edge_connectivity(G) < 3: return None
    out=[]
    for M in perfect_matchings(n, edges):
        Fset = set(range(len(edges))) - set(M)
        npm, ng, ok = test_core(n, edges, Fset)
        # 3-cut of M edges?
        out.append((npm, ng, ok))
    return out
named = {"Petersen": nx.petersen_graph(), "K4": nx.complete_graph(4), "prism": nx.circular_ladder_graph(3),
         "cube": nx.hypercube_graph(3), "K33": nx.complete_bipartite_graph(3,3), "Heawood": nx.heawood_graph(),
         "dodecahedron": nx.dodecahedral_graph(), "Mobius-Kantor": nx.moebius_kantor_graph(), "Pappus": nx.pappus_graph()}
for k,G in named.items():
    o = run_graph(k,G)
    print(f"{k}: cores (labelled M) {len(o)}, every PM good: {sum(a==b for a,b,_ in o)}, law exists: {sum(c for *_,c in o)}")
for n in (8,10,12,14):
    tot=0; law=0; allg=0; ng=0
    for t in range(40 if n<14 else 15):
        G = nx.random_regular_graph(3, n, seed=1000*n+t)
        o = run_graph("r",G)
        if o is None: continue
        ng+=1; tot+=len(o); law+=sum(c for *_,c in o); allg+=sum(a==b for a,b,_ in o)
    print(f"random cubic 3EC n={n}: graphs {ng}, cores (labelled M) {tot}, every PM good: {allg}, law exists: {law}")
