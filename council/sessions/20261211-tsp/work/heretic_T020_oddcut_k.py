"""HERETIC T020: on cores with an odd half-cycle (n<=10): k = smallest odd number of M-edges leaving a union of half-cycles;
compare rho*(core,e) with 1+1/k."""
import sys, itertools, networkx as nx
from heretic_T020_chainroot import *
tab={}
for n in (6,8,10):
    for gi,G in enumerate(cubic_graphs(n)):
        G=nx.convert_node_labels_to_integers(G)
        E=[(min(a,b),max(a,b)) for a,b in G.edges()]
        seen=[]
        for M in perfect_matchings(G):
            Cedges=[e for e in E if e not in M]
            comps=[set(c) for c in nx.connected_components(nx.Graph(Cedges))]
            if all(len(c)%2==0 for c in comps): continue
            if not subtour_ok(n,list(M)+Cedges,[1.0]*len(M)+[0.5]*len(Cedges)): continue
            H=nx.Graph(); H.add_nodes_from(range(n))
            for e in E: H.add_edge(*e,w=(1 if e in M else 0))
            if any(nx.is_isomorphic(H,K,edge_match=lambda a,b:a['w']==b['w']) for K in seen): continue
            seen.append(H)
            k=min(len([m for m in M if (m[0] in S)!=(m[1] in S)])
                  for r in range(1,len(comps)) for sub in itertools.combinations(range(len(comps)),r)
                  for S in [set().union(*[comps[i] for i in sub])]
                  if len([m for m in M if (m[0] in S)!=(m[1] in S)])%2==1)
            for e in M:
                rs=rho_star(n,list(M),Cedges,e)[0]
                key=(n,k,round(rs,5)); tab[key]=tab.get(key,0)+1
print("(n, smallest odd 1-edge cut k, rho*): count")
for key in sorted(tab): print("  ",key,tab[key], "  1+1/k=",round(1+1/key[1],5))
