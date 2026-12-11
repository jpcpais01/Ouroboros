"""SKEPTIC idea round: exact value of the 'tree distribution + optimal fractional T-join' game on small
half-integral instances whose only min cuts are vertex stars (4-regular, 4-edge-connected, edge-transitive, so the
uniform spanning tree is the max-entropy tree with marginals (n-1)/n * x).

  val = min t  s.t.  y_T(delta(S)) >= 1 for every tree T and every T-odd cut S,   E_T[y_T(e)] <= t * x_e  for all e.
By LP duality val = max_c E[c(J_T)]/c(x): the exact worst-case (over costs) expected join cost of the algorithm,
relative to the LP value.  Ratio of the algorithm vs the LP = (tree marginal)/x + val.
Also reports the 'simple rule' y_e = 1/6 if every min cut through e is T-even else 1/4  (feasible because all cuts
are even, so non-min cuts have >= 6 edges).
"""
import itertools, sys
import networkx as nx, numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
from fractions import Fraction as F

def spanning_trees(n, edges):
    out=[]
    for comb in itertools.combinations(range(len(edges)), n-1):
        g=nx.Graph(); g.add_nodes_from(range(n)); g.add_edges_from(edges[i] for i in comb)
        if g.number_of_edges()==n-1 and nx.is_connected(g): out.append(comb)
    return out

def run(name, n, edges):
    m=len(edges); x=F(1,2)
    trees=spanning_trees(n,edges)
    cuts=[]
    for r in range(1,n//2+1):
        for S in itertools.combinations(range(n),r):
            if r*2==n and 0 not in S: continue
            Sset=set(S); d=[i for i,(u,v) in enumerate(edges) if (u in Sset)!=(v in Sset)]
            cuts.append((Sset,d))
    mincuts=[d for S,d in cuts if len(d)==4]
    assert min(len(d) for S,d in cuts)==4
    # simple rule
    ey=[F(0)]*m; pe=[F(0)]*m
    for T in trees:
        Ts=set(T)
        odd=[d for d in mincuts if len(Ts&set(d))%2==1]
        badedges=set(i for d in odd for i in d)
        for e in range(m):
            if e in badedges: ey[e]+=F(1,4)
            else: ey[e]+=F(1,6); pe[e]+=1
    N=len(trees); ey=[v/N for v in ey]; pe=[v/N for v in pe]
    marg=F(n-1,m)
    print(f"{name}: n={n} m={m} trees={N} mincuts={len(mincuts)} (vertex stars only: {len(mincuts)==n})")
    print(f"  tree marginal/x = {marg/x} ; P[all min cuts through e even] min={min(pe)} max={max(pe)}")
    print(f"  simple rule: max_e E[y_e]/x_e = {float(max(ey)/x):.6f}  -> ratio vs LP {float(marg/x+max(ey)/x):.6f} (Christofides-type bound would be {float(marg/x)+0.5:.6f})")
    # exact LP
    # variables: y[k,e] at index k*m+e, t at index N*m
    rows=[];cols=[];vals=[];rhs=[];r=0
    for k,T in enumerate(trees):
        Ts=set(T)
        for S,d in cuts:
            if len(Ts&set(d))%2==1:
                for e in d: rows.append(r);cols.append(k*m+e);vals.append(-1.0)
                rhs.append(-1.0); r+=1
    for e in range(m):
        for k in range(N): rows.append(r);cols.append(k*m+e);vals.append(1.0)
        rows.append(r);cols.append(N*m);vals.append(-N*0.5); rhs.append(0.0); r+=1
    A=sp.csr_matrix((vals,(rows,cols)),shape=(r,N*m+1))
    cobj=np.zeros(N*m+1); cobj[-1]=1
    res=linprog(cobj,A_ub=A,b_ub=np.array(rhs),bounds=(0,None),method='highs')
    assert res.status==0, res.message
    v=res.fun
    print(f"  exact LP: val = max_c E c(J)/c(x) = {v:.6f} -> exact ratio of (uniform tree + min join) vs LP = {float(marg/x)+v:.6f}")
    sys.stdout.flush()

K5=[(i,j) for i in range(5) for j in range(i+1,5)]
octa=[(i,j) for i in range(6) for j in range(i+1,6) if j-i!=3]
run("K5 (x=1/2)",5,K5)
run("octahedron K222 (x=1/2)",6,octa)
# circulant C8(1,3)? check 4-edge-connected with only trivial min cuts; and K_{4,4}
K44=[(i,j) for i in range(4) for j in range(4,8)]
run("K44 (x=1/2)",8,K44)
