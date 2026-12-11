"""SKEPTIC idea round: the FLOORED min-cut game on single-level half-integral instances (all min cuts = vertex stars).
  val_fl = min t : y_T >= 1/6 on every edge, y_T(delta(v)) >= 1 for every T-odd vertex v, E_T[y_T(e)] <= t*x_e.
Any such y_T is a feasible fractional O-join (all cuts are even; non-min cuts have >= 6 edges).  Uniform trees.
Ratio certified by this method = (n-1)/n + val_fl   (tree marginal (n-1)/n * x)."""
import itertools, numpy as np, scipy.sparse as sp, networkx as nx
from scipy.optimize import linprog
def trees_of(n,edges):
    out=[]
    for comb in itertools.combinations(range(len(edges)),n-1):
        g=nx.Graph(); g.add_nodes_from(range(n)); g.add_edges_from(edges[i] for i in comb)
        if nx.is_connected(g): out.append(comb)
    return out
def run(name,n,edges):
    m=len(edges); trees=trees_of(n,edges); N=len(trees)
    star=[[i for i,(u,v) in enumerate(edges) if v_ in (u,v)] for v_ in range(n)]
    rows=[];cols=[];vals=[];rhs=[];r=0
    for k,T in enumerate(trees):
        deg=[0]*n
        for i in T:
            u,v=edges[i]; deg[u]+=1; deg[v]+=1
        for v_ in range(n):
            if deg[v_]%2:
                for e in star[v_]: rows.append(r);cols.append(k*m+e);vals.append(-1.0)
                rhs.append(-1.0); r+=1
    for e in range(m):
        for k in range(N): rows.append(r);cols.append(k*m+e);vals.append(1.0)
        rows.append(r);cols.append(N*m);vals.append(-N*0.5); rhs.append(0.0); r+=1
    A=sp.csr_matrix((vals,(rows,cols)),shape=(r,N*m+1)); c=np.zeros(N*m+1); c[-1]=1
    bounds=[(1/6,None)]*(N*m)+[(0,None)]
    res=linprog(c,A_ub=A,b_ub=np.array(rhs),bounds=bounds,method='highs'); assert res.status==0
    print(f"{name}: trees={N} val_fl={res.fun:.6f}  (x/2 baseline 0.5, floor 1/3) -> certified ratio {(n-1)/n+res.fun:.6f}; in 'n->inf normalisation' 1+val_fl = {1+res.fun:.6f}")
run("K5",5,[(i,j) for i in range(5) for j in range(i+1,5)])
run("octahedron",6,[(i,j) for i in range(6) for j in range(i+1,6) if j-i!=3])
