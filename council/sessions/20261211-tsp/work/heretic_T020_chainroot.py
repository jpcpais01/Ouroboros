"""HERETIC T020. R(rho) at a root INSIDE a long 1-chain, on compactified cores.
Core: cubic graph = 2-factor C (x=1/2) + perfect matching M (x=1), x a subtour point.
Every M-edge is an infinitely long 1-path (Architect's Subdivision Lemma: mult in {1,2} wlog),
the root u sits inside the chain e=(s,t).  Then R(rho) at (u, d = mu*chi_{first edge}) reads
    (2-rho) P + (rho-1) C <= rho * z,   z = x restricted to G-e,
P in hull of s-t path-tours of G-e, C in hull of closed tours of G-e (proof in the turn text).
We compute rho*(core,e) = min rho for which this is feasible (one LP, linear in (lambda,rho)).
R(4/3) at this root  <=>  rho* <= 4/3.   Float HiGHS; no certificates.
usage: python3 heretic_T020_chainroot.py N [maxgraphs]
"""
import sys, itertools, numpy as np, networkx as nx
from scipy.optimize import linprog

def cubic_graphs(n, tries=4000, seed=1):
    out=[]
    for k in range(tries):
        G=nx.random_regular_graph(3,n,seed=seed+k)
        if not nx.is_connected(G) or nx.edge_connectivity(G)<2: continue
        if any(nx.is_isomorphic(G,H) for H in out): continue
        out.append(G)
    return out

def perfect_matchings(G):
    nodes=sorted(G.nodes())
    res=[]
    def rec(rem,cur):
        if not rem: res.append(list(cur)); return
        v=rem[0]
        for w in G[v]:
            if w in rem:
                rec([a for a in rem if a not in (v,w)],cur+[(min(v,w),max(v,w))])
    rec(nodes,[]); return res

def subtour_ok(n,edges,x):
    for mask in range(1,2**(n-1)):
        val=0.0
        for (a,b),w in zip(edges,x):
            if ((mask>>a)&1)!=((mask>>b)&1): val+=w
        if val<2-1e-9: return False
    return True

def connected(n,edges,row):
    par=list(range(n))
    def f(a):
        while par[a]!=a:
            par[a]=par[par[a]]; a=par[a]
        return a
    for (a,b),m in zip(edges,row):
        if m:
            ra,rb=f(a),f(b)
            if ra!=rb: par[ra]=rb
    r=f(0)
    return all(f(v)==r for v in range(n))

def tours(n,Medges,Cedges,s,t):
    """all connected spanning multigraphs, M mult in {1,2}, C mult in {0,1,2}; returns (closed, path) arrays"""
    edges=Medges+Cedges
    kM,kC=len(Medges),len(Cedges)
    digs=np.array(list(itertools.product((0,1,2),repeat=kC)),dtype=np.int8)
    masksC=np.array([(1<<a)^(1<<b) for a,b in Cedges],dtype=np.int64)
    keyC=np.bitwise_xor.reduce((digs==1)*masksC,axis=1)
    closed=[];path=[]
    target=(1<<s)^(1<<t)
    for mp in itertools.product((1,2),repeat=kM):
        km=0
        for (a,b),m in zip(Medges,mp):
            if m==1: km^=(1<<a)^(1<<b)
        key=keyC^km
        for want,store in ((0,closed),(target,path)):
            idx=np.nonzero(key==want)[0]
            for i in idx:
                row=list(mp)+list(digs[i])
                if connected(n,edges,row): store.append(row)
    return edges,np.array(closed,dtype=float),np.array(path,dtype=float)

def rho_star(n,Medges,Cedges,e):
    s,t=e
    Mrest=[m for m in Medges if m!=e]
    edges,Cl,Pa=tours(n,Mrest,Cedges,s,t)
    if len(Cl)==0 or len(Pa)==0: return None,len(Cl),len(Pa),None
    z=np.array([1.0]*len(Mrest)+[0.5]*len(Cedges))
    nP,nC=len(Pa),len(Cl)
    # vars: lamP (nP), lamC (nC), rho
    c=np.zeros(nP+nC+1); c[-1]=1
    A_ub=np.hstack([Pa.T,Cl.T,-z.reshape(-1,1)]); b_ub=np.zeros(len(edges))
    A_eq=np.zeros((2,nP+nC+1)); A_eq[0,:nP]=1; A_eq[0,-1]=1; A_eq[1,nP:nP+nC]=1; A_eq[1,-1]=-1
    b_eq=np.array([2.0,-1.0])
    r=linprog(c,A_ub=A_ub,b_ub=b_ub,A_eq=A_eq,b_eq=b_eq,bounds=[(0,None)]*(nP+nC)+[(1,2)],method='highs')
    if r.status!=0: return None,nC,nP,None
    dual=-r.ineqlin.marginals
    return r.x[-1],nC,nP,(edges,dual)

if __name__=="__main__":
    n=int(sys.argv[1]); maxg=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
    Gs=cubic_graphs(n)[:maxg]
    print(f"n={n}: {len(Gs)} connected bridgeless cubic graphs found (random generation + iso-dedupe)")
    worst=(0,None); count=0; hist={}
    for gi,G in enumerate(Gs):
        G=nx.convert_node_labels_to_integers(G)
        E=[(min(a,b),max(a,b)) for a,b in G.edges()]
        seen=[]
        for M in perfect_matchings(G):
            Cedges=[e for e in E if e not in M]
            x=[1.0]*len(M)+[0.5]*len(Cedges)
            if not subtour_ok(n,list(M)+Cedges,x): continue
            # dedupe (G,M) up to isomorphism
            H=nx.Graph(); H.add_nodes_from(range(n))
            for e in E: H.add_edge(*e,w=(1 if e in M else 0))
            if any(nx.is_isomorphic(H,K,edge_match=lambda a,b:a['w']==b['w']) for K in seen): continue
            seen.append(H)
            cyc=sorted(len(c) for c in nx.connected_components(nx.Graph(Cedges)))
            for e in M:
                rs,nC,nP,info=rho_star(n,list(M),Cedges,e)
                count+=1
                if rs is None:
                    print(f"  g{gi} M={M} e={e} cycles={cyc}: INFEASIBLE/empty (closed={nC}, path={nP})"); continue
                key=round(rs,6); hist[key]=hist.get(key,0)+1
                flag=" <-- ABOVE 4/3" if rs>4/3+1e-7 else (" (=4/3)" if abs(rs-4/3)<1e-7 else "")
                if rs>=4/3-1e-7 or rs>worst[0]:
                    print(f"  g{gi} cycles={cyc} M={M} e={e}: rho*={rs:.6f} mu*={2-2/rs:.6f} closed={nC} path={nP}{flag}",flush=True)
                if rs>worst[0]: worst=(rs,(gi,M,e,cyc,info))
    print(f"instances (core,M,chain): {count}")
    print("histogram of rho*:",sorted(hist.items()))
    rs,(gi,M,e,cyc,info)=worst
    print(f"max rho* = {rs:.9f}  (mu*={2-2/rs:.9f}) at g{gi} cycles={cyc} M={M} e={e}")
    edges,dual=info
    print("  dual cost on edges of G-e:",[(ed,round(float(d),5)) for ed,d in zip(edges,dual)])
