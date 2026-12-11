"""SKEPTIC idea round: ROBUST (top-down, no charging between levels) floored LP on one piece of the min-cut hierarchy.
Piece H = 4-regular 4-edge-connected graph with only trivial min cuts, vertex p = 'everything outside this piece'.
Edges at p ('going higher') are assumed pessimistically at the floor y = 1/6 and are NOT charged to this piece.
  val_rob(H,p) = min t : y_T(e) >= 1/6 (interior e),  y_T(delta(v)) >= 1 for each T-odd v != p  (edges to p count 1/6),
                         E_T[y_T(e)] <= t * x_e  for interior e.          Trees: uniform on H (edge-transitive H).
If val_rob(H,p) <= v* for every piece, then gluing the pieces' solutions is a feasible O-join for the whole hierarchy
with E[y_e] <= v* x_e for EVERY edge, with no inter-level charging (ratio <= 1 + v*)."""
import itertools, numpy as np, scipy.sparse as sp, networkx as nx
from scipy.optimize import linprog
def trees_of(n,edges):
    out=[]
    for comb in itertools.combinations(range(len(edges)),n-1):
        g=nx.Graph(); g.add_nodes_from(range(n)); g.add_edges_from(edges[i] for i in comb)
        if nx.is_connected(g): out.append(comb)
    return out
def run(name,n,edges,p=0,theta=1/6):
    m=len(edges); trees=trees_of(n,edges); N=len(trees)
    interior=[i for i,(u,v) in enumerate(edges) if p not in (u,v)]
    idx={e:j for j,e in enumerate(interior)}; mi=len(interior)
    rows=[];cols=[];vals=[];rhs=[];r=0
    for k,T in enumerate(trees):
        deg=[0]*n
        for i in T:
            u,v=edges[i]; deg[u]+=1; deg[v]+=1
        for w in range(n):
            if w!=p and deg[w]%2:
                nb=0
                for i,(u,v) in enumerate(edges):
                    if w in (u,v):
                        if i in idx: rows.append(r);cols.append(k*mi+idx[i]);vals.append(-1.0)
                        else: nb+=1
                rhs.append(-(1.0-theta*nb)); r+=1
    for e in interior:
        for k in range(N): rows.append(r);cols.append(k*mi+idx[e]);vals.append(1.0)
        rows.append(r);cols.append(N*mi);vals.append(-N*0.5); rhs.append(0.0); r+=1
    A=sp.csr_matrix((vals,(rows,cols)),shape=(r,N*mi+1)); c=np.zeros(N*mi+1); c[-1]=1
    res=linprog(c,A_ub=A,b_ub=np.array(rhs),bounds=[(1/6,None)]*(N*mi)+[(0,None)],method='highs'); assert res.status==0
    print(f"{name}, boundary assumed at {theta:.4f}: val_rob = {res.fun:.6f}  -> 1+val_rob = {1+res.fun:.6f}")
K5=[(i,j) for i in range(5) for j in range(i+1,5)]
octa=[(i,j) for i in range(6) for j in range(i+1,6) if j-i!=3]
run("K5, p=vertex0 (all 4 children touch the boundary)",5,K5)
run("octahedron, p=vertex0",6,octa)
