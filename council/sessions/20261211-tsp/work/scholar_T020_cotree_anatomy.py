# SCHOLAR T020: brute-force check of "Lemma MG" (cotree anatomy in 4-regular graphs).
# For every spanning tree T of G (4-regular), K = G - T:
#  (i)  dim Z(K) = c(K) + 1   (c counts isolated vertices)
#  (ii) every vertex of T-degree 3 is the end of a pendant bridge of K; beta(T) >= ceil(n3/2)
#  (iii) K bridgeless  => T has no vertex of degree 3
#  (iv) K connected and bridgeless  <=> ... => T is a Hamiltonian path (and K is a theta)
#  (v)  parity: number of odd-size components of a connected cotree = [n even]
import itertools, networkx as nx
def graphs():
    yield "K5", nx.complete_graph(5)
    yield "C7(1,2)", nx.circulant_graph(7,[1,2])
    yield "C8(1,2)", nx.circulant_graph(8,[1,2])
    yield "octahedron", nx.octahedral_graph()
    yield "C9(1,3)", nx.circulant_graph(9,[1,3])
for name,G in graphs():
    n=G.number_of_nodes(); E=list(G.edges()); assert all(d==4 for _,d in G.degree())
    lam=nx.edge_connectivity(G)
    ntrees=0; bad=0; cb_conn=0; cb_any=0; conn=0; minbeta=10**9
    for Tset in itertools.combinations(range(len(E)), n-1):
        T=nx.Graph(); T.add_nodes_from(G.nodes()); T.add_edges_from(E[i] for i in Tset)
        if not nx.is_connected(T): continue
        ntrees+=1
        K=nx.Graph(); K.add_nodes_from(G.nodes()); K.add_edges_from(E[i] for i in range(len(E)) if i not in Tset)
        c=nx.number_connected_components(K)
        dimZ=K.number_of_edges()-n+c
        br=list(nx.bridges(K)); beta=len(br); minbeta=min(minbeta,beta)
        n3=[v for v in G if T.degree(v)==3]
        ok = (dimZ==c+1)
        ok &= all(K.degree(v)==1 and any(v in b for b in br) for v in n3)
        ok &= beta >= (len(n3)+1)//2
        if beta==0:
            cb_any+=1; ok &= (len(n3)==0)
        if c==1:
            conn+=1
            odd=sum(1 for comp in nx.connected_components(K) if K.subgraph(comp).number_of_edges()%2==1)
            ok &= (odd == (1 if n%2==0 else 0))
            if beta==0:
                cb_conn+=1
                ok &= all(T.degree(v)<=2 for v in G)
                ok &= sorted(d for _,d in K.degree())==[2]*(n-2)+[3,3]
        if not ok: bad+=1
    print(f"{name}: n={n} lambda={lam} trees={ntrees} connected-cotree={conn} bridgeless-cotree={cb_any} "
          f"connected+bridgeless={cb_conn} min beta={minbeta} violations={bad}")
