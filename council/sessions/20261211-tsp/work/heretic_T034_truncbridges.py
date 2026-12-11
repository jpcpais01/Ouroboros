# HERETIC T034: doubled-subdivided truncation G_Gamma of a cubic graph Gamma (m vertices):
# claim (proven in the turn): every spanning tree T has >= m/2 - 1 bridges in its cotree K = G - T.
# Here: sanity checks (4-regular, min cut 4) and random trees + hill climbing for min #bridges.
import random, itertools, sys
import networkx as nx

def build(Gam):
    # corners (v,e) for each vertex v and incident edge e; mids ('m',e)
    E = []  # list of (u,v) with multiplicity
    for v in Gam.nodes():
        inc = [tuple(sorted(e)) for e in Gam.edges(v)]
        assert len(inc) == 3
        for a, b in itertools.combinations(inc, 2):
            E.append(((v, a), (v, b)))
    for e in Gam.edges():
        e = tuple(sorted(e)); u, v = e
        for c in ((u, e), (v, e)):
            E.append((c, ('m', e))); E.append((c, ('m', e)))
    V = sorted({x for ed in E for x in ed}, key=str)
    idx = {x: i for i, x in enumerate(V)}
    return len(V), [(idx[a], idx[b]) for a, b in E]

def mincut(n, E):
    H = nx.Graph()
    for a, b in E:
        if H.has_edge(a, b): H[a][b]['weight'] += 1
        else: H.add_edge(a, b, weight=1)
    return nx.stoer_wagner(H)[0]

def bridges_of_cotree(n, E, tree):  # tree = set of edge indices
    H = nx.Graph(); H.add_nodes_from(range(n)); mult = {}
    for i, (a, b) in enumerate(E):
        if i in tree: continue
        k = (min(a, b), max(a, b)); mult[k] = mult.get(k, 0) + 1
        H.add_edge(a, b)
    return sum(1 for (a, b) in nx.bridges(H) if mult[(min(a, b), max(a, b))] == 1)

def random_tree(n, E, w=None):
    order = list(range(len(E)))
    if w is None: random.shuffle(order)
    else: order.sort(key=lambda i: w[i])
    p = list(range(n))
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    T = set()
    for i in order:
        a, b = f(E[i][0]), f(E[i][1])
        if a != b: p[a] = b; T.add(i)
    return T

def hill(n, E, steps):
    w = [random.random() for _ in E]
    T = random_tree(n, E, w); best = bridges_of_cotree(n, E, T)
    for _ in range(steps):
        w2 = list(w)
        for i in random.sample(range(len(E)), 3): w2[i] = random.random()
        T2 = random_tree(n, E, w2); b2 = bridges_of_cotree(n, E, T2)
        if b2 <= best: w, best = w2, b2
    return best

random.seed(1)
graphs = {'prism': nx.circular_ladder_graph(3), 'K33': nx.complete_bipartite_graph(3, 3),
          'cube': nx.hypercube_graph(3), 'Petersen': nx.petersen_graph(),
          'Mobius-Kantor': nx.moebius_kantor_graph(), 'dodecahedron': nx.dodecahedral_graph()}
for name, Gam in graphs.items():
    Gam = nx.convert_node_labels_to_integers(Gam)
    m = Gam.number_of_nodes(); n, E = build(Gam)
    deg = [0] * n
    for a, b in E: deg[a] += 1; deg[b] += 1
    assert set(deg) == {4} and len(E) == 2 * n
    lam = mincut(n, E)
    lo = min(bridges_of_cotree(n, E, random_tree(n, E)) for _ in range(2000))
    hc = min(hill(n, E, 1500) for _ in range(12))
    bound = m // 2 - 1
    print(f"{name:14s} m={m:2d} n={n:3d} mincut={lam} bound m/2-1={bound}  min bridges: random={lo} hill={hc}  "
          f"violations={'NONE' if min(lo,hc)>=bound else 'YES'}  pi*<= {(n+1-bound)}/{2*n} = {(n+1-bound)/(2*n):.4f}")
