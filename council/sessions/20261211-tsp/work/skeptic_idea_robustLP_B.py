"""SKEPTIC idea round, corrected convention (KKO half-integral sampling): inside a tight set P the tree restricted to
P is a spanning tree of P, so on the piece  P/children  the tree T_P is a spanning tree on the CHILDREN only
(max entropy with marginals x; for K4 / K_{2,2,2}-minus-vertex see below), and which boundary edges (edges leaving P)
are in the tree is decided at higher levels: an arbitrary pattern B, independent of T_P.
  val_rob(piece) = max_B  min t :  y >= 1/6 on interior edges; for each child w with deg_{T_P}(w)+|B at w| odd:
                    y(interior edges at w) >= 1 - (1/6)*(number of boundary edges at w);   E_{T_P}[y_e] <= t*x_e.
"""
import itertools, numpy as np, scipy.sparse as sp, networkx as nx
from scipy.optimize import linprog
def trees_of(n,edges):
    out=[]
    for comb in itertools.combinations(range(len(edges)),n-1):
        g=nx.Graph(); g.add_nodes_from(range(n)); g.add_edges_from(edges[i] for i in comb)
        if nx.is_connected(g): out.append(comb)
    return out
def solve(n,edges,trees,w8,bnd,B):
    # bnd[w] = number of boundary edges at child w ; B[w] = number of those in the tree
    m=len(edges); N=len(trees)
    rows=[];cols=[];vals=[];rhs=[];r=0
    for k,T in enumerate(trees):
        deg=[0]*n
        for i in T:
            u,v=edges[i]; deg[u]+=1; deg[v]+=1
        for w in range(n):
            if (deg[w]+B[w])%2:
                for i,(u,v) in enumerate(edges):
                    if w in (u,v): rows.append(r);cols.append(k*m+i);vals.append(-1.0)
                rhs.append(-(1.0-bnd[w]/6)); r+=1
    for e in range(m):
        for k in range(N): rows.append(r);cols.append(k*m+e);vals.append(w8[k])
        rows.append(r);cols.append(N*m);vals.append(-0.5); rhs.append(0.0); r+=1
    A=sp.csr_matrix((vals,(rows,cols)),shape=(r,N*m+1)); c=np.zeros(N*m+1); c[-1]=1
    res=linprog(c,A_ub=A,b_ub=np.array(rhs),bounds=[(1/6,None)]*(N*m)+[(0,None)],method='highs'); assert res.status==0
    return res.fun
def run(name,n,edges,bnd,weights=None):
    trees=trees_of(n,edges); N=len(trees)
    w8=np.ones(N)/N if weights is None else weights(trees)
    marg=np.zeros(len(edges))
    for k,T in enumerate(trees):
        for i in T: marg[i]+=w8[k]
    print(f"{name}: {N} trees, tree marginals min {marg.min():.4f} max {marg.max():.4f} (want 0.5)")
    worst=(0,None)
    for B in itertools.product(*[range(b+1) for b in bnd]):
        v=solve(n,edges,trees,w8,bnd,B)
        print(f"   boundary edges in tree at children {B}: val = {v:.6f}")
        if v>worst[0]: worst=(v,B)
    print(f"  => val_rob = {worst[0]:.6f} at B={worst[1]}  -> ratio certified for hierarchies of such pieces: {1+worst[0]:.6f}")
K4=[(i,j) for i in range(4) for j in range(i+1,4)]
run("piece K5-minus-p = K4, each child has 1 boundary edge",4,K4,[1,1,1,1])
