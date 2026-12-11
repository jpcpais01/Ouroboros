"""HERETIC T020, second pass: same LP as heretic_T020_chainroot.py, every row printed, with
  oddcut(e) = exists a union S of half-cycles with an ODD number of M-edges leaving, e among them
              (= a violated blossom inequality with handle S whose teeth include e)
  even      = all half-cycles even (<=> x satisfies every blossom inequality, see turn text)
usage: python3 heretic_T020_chainroot_blossom.py N [evenonly] [maxgraphs] [seed]
"""
import sys, itertools, networkx as nx
from heretic_T020_chainroot import *
n=int(sys.argv[1]); evenonly=len(sys.argv)>2 and sys.argv[2]=='1'
maxg=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
seed=int(sys.argv[4]) if len(sys.argv)>4 else 1
Gs=cubic_graphs(n,tries=(4000 if n<=10 else 600),seed=seed)[:maxg]
print(f"n={n}: {len(Gs)} cubic graphs; evenonly={evenonly}")
table={}
for gi,G in enumerate(Gs):
    G=nx.convert_node_labels_to_integers(G)
    E=[(min(a,b),max(a,b)) for a,b in G.edges()]
    seen=[]
    for M in perfect_matchings(G):
        Cedges=[e for e in E if e not in M]
        comps=[set(c) for c in nx.connected_components(nx.Graph(Cedges))]
        cyc=sorted(len(c) for c in comps)
        even=all(k%2==0 for k in cyc)
        if evenonly and not even: continue
        if not subtour_ok(n,list(M)+Cedges,[1.0]*len(M)+[0.5]*len(Cedges)): continue
        H=nx.Graph(); H.add_nodes_from(range(n))
        for e in E: H.add_edge(*e,w=(1 if e in M else 0))
        if any(nx.is_isomorphic(H,K,edge_match=lambda a,b:a['w']==b['w']) for K in seen): continue
        seen.append(H)
        for e in M:
            odd=False
            for r in range(1,len(comps)):
                for sub in itertools.combinations(range(len(comps)),r):
                    S=set().union(*[comps[i] for i in sub])
                    cut=[m for m in M if (m[0] in S)!=(m[1] in S)]
                    if len(cut)%2==1 and e in cut: odd=True
            rs,nC,nP,info=rho_star(n,list(M),Cedges,e)
            key=(round(rs,5) if rs else None, odd, even)
            table[key]=table.get(key,0)+1
            print(f"g{gi} cycles={cyc} e={e} rho*={rs:.6f} oddcut={odd} even={even}",flush=True)
print("SUMMARY (rho*, e in an odd 1-edge cut, all cycles even): count")
for k in sorted(table,key=str): print("  ",k,table[k])
