# SKEPTIC T034: independent check of INTUITIONIST's Theorem K (T032): L2, L3, (H3) <=> all trail graphs 3-edge-connected,
# the cost bound, theta*, and a NON-trivial family: square cores whose trail graph is cubic (K33 / prism, 9 squares, n=36).
import itertools, random, sys, networkx as nx
import numpy as np
from scipy.optimize import linprog
def comps(n, pairs):
    p=list(range(n))
    def f(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    for u,v in pairs: p[f(u)]=f(v)
    return [f(v) for v in range(n)]
def pi_edges(sq, bit):
    a,b,c,d=sq
    return [(a,b),(c,d)] if bit==0 else [(b,c),(d,a)]
def trail(n, squares, M, T):
    cp=comps(n, list(M)+[e for s,t in zip(squares,T) for e in pi_edges(s,t)])
    A=[]
    for s,t in zip(squares,T):
        (p,q),(r,w)=pi_edges(s,t)
        A.append((cp[p],cp[r]))
    return cp, A
def edge_conn(A):
    nodes={u for e in A for u in e}
    if len(nodes)==1: return 99
    G=nx.Graph(); G.add_nodes_from(nodes)
    for u,v in A:
        if u!=v:
            G.add_edge(u,v,weight=G[u][v]['weight']+1 if G.has_edge(u,v) else 1)
    if not nx.is_connected(G): return 0
    return nx.stoer_wagner(G)[0]
def subtour(n, squares, M):
    G=nx.Graph(); G.add_nodes_from(range(n))
    def add(u,v,w):
        if u==v: return
        G.add_edge(u,v,weight=(G[u][v]['weight'] if G.has_edge(u,v) else 0)+w)
    for a,b,c,d in squares:
        for u,v in ((a,b),(b,c),(c,d),(d,a)): add(u,v,1)   # weights doubled: half-edge = 1
    for u,v in M: add(u,v,2)
    if not nx.is_connected(G): return False
    return nx.stoer_wagner(G)[0]>=4
def H3_bruteforce(n, squares, M):
    # True iff NO set S has delta(S) = opposite half-edge pairs of exactly two squares
    E=[]
    for k,(a,b,c,d) in enumerate(squares):
        E+= [(a,b,k,0),(b,c,k,1),(c,d,k,0),(d,a,k,1)]
    for mask in range(1,1<<(n-1)):
        S=(mask<<1)|1
        if any(((S>>u)&1)!=((S>>v)&1) for u,v in M): continue
        cut=[(k,t) for (u,v,k,t) in E if ((S>>u)&1)!=((S>>v)&1)]
        if len(cut)==4:
            ks=sorted(cut)
            if ks[0]==ks[1] and ks[2]==ks[3] and ks[0][0]!=ks[2][0]: return False
    return True
def is_ham(n, squares, M, T):
    return len(set(comps(n, list(M)+[e for s,t in zip(squares,T) for e in pi_edges(s,t)])))==1
def mst_weight(A, g):
    # Kruskal on trail graph, returns (weight, tree square indices)
    nodes=sorted({u for e in A for u in e}); p={u:u for u in nodes}
    def f(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    w=0; U=[]
    for k in sorted(range(len(A)), key=lambda k:g[k]):
        u,v=A[k]
        if f(u)!=f(v): p[f(u)]=f(v); w+=g[k]; U.append(k)
    assert len(U)==len(nodes)-1
    return w,U
def theta_star(n, squares, M):
    r=len(squares)
    hams=[T for T in itertools.product((0,1),repeat=r) if is_ham(n,squares,M,T)]
    if not hams: return None, 0
    c=np.zeros(len(hams)+1); c[-1]=1
    Aub=[]; 
    for k in range(r):
        for b in (0,1):
            Aub.append([1.0 if T[k]==b else 0.0 for T in hams]+[-1.0])
    res=linprog(c,A_ub=np.array(Aub),b_ub=np.zeros(2*r),A_eq=np.array([[1.0]*len(hams)+[0.0]]),b_eq=[1.0],bounds=[(0,None)]*(len(hams)+1),method='highs')
    return res.fun, len(hams)
def check_core(n, squares, M, rng, brute, st):
    r=len(squares)
    allT=list(itertools.product((0,1),repeat=r))
    lam=[]; 
    for T in allT:
        cp,A=trail(n,squares,M,T); lam.append(edge_conn(A))
    h3=min(lam)>=3; h4=min(lam)>=4
    if brute:
        assert H3_bruteforce(n,squares,M)==h3, "L3 equivalence fails"
        st['L3_equiv_checked']+=1
    assert min(lam)>=2, "trail graph with a bridge on a subtour point"
    th,nh=theta_star(n,squares,M)
    st['cores']+=1
    assert nh>0
    if h3:
        st['H3']+=1
        assert th<=2/3+1e-9, ("THEOREM K VIOLATED", th)
        if th>0.5+1e-9: st['H3_theta>1/2']+=1; st['max_theta_H3']=max(st['max_theta_H3'],th)
        if h4: assert th<=0.5+1e-9, "4-connected part violated"
        # constructive bound: random and 0/1 costs
        for trial in range(40):
            if trial%2: cost=[[rng.choice((0,1)) for _ in range(2)] for _ in range(r)]
            else: cost=[[rng.random() for _ in range(2)] for _ in range(r)]
            T0=tuple(0 if cost[k][0]<=cost[k][1] else 1 for k in range(r))
            g=[abs(cost[k][0]-cost[k][1]) for k in range(r)]
            cp,A=trail(n,squares,M,T0)
            w,U=mst_weight(A,g)
            T1=tuple(1-T0[k] if k in U else T0[k] for k in range(r))
            assert is_ham(n,squares,M,T1), "L2 fails"
            tot=sum(cost[k][T1[k]] for k in range(r))
            bound=sum(min(cost[k])/3+2*max(cost[k])/3 for k in range(r))
            assert tot<=bound+1e-9, ("cost bound fails",tot,bound)
            st['cost_checks']+=1
    else:
        st['max_theta_notH3']=max(st['max_theta_notH3'],th)
    return h3,h4,th
st=dict(cores=0,H3=0,L3_equiv_checked=0,cost_checks=0,max_theta_H3=0.5,max_theta_notH3=0.0); st['H3_theta>1/2']=0
rng=random.Random(11)
# (1) random square cores, r=2,3,4 (brute-force H3), r=5,6
for r,cnt,brute in ((2,40,True),(3,150,True),(4,60,True),(5,150,False),(6,100,False)):
    n=4*r; got=0; tries=0
    while got<cnt and tries<20000:
        tries+=1
        perm=list(range(n)); rng.shuffle(perm)
        squares=[tuple(perm[4*k:4*k+4]) for k in range(r)]
        q=list(range(n)); rng.shuffle(q); M=[(q[2*i],q[2*i+1]) for i in range(n//2)]
        if not subtour(n,squares,M): continue
        check_core(n,squares,M,rng,brute,st); got+=1
    print('random r=%d: %d cores (of %d tries)'%(r,got,tries), st, flush=True)
# (2) cubic trail graphs: K33 and prism, 9 squares, n=36, random twists and random port orders
for name,A0 in (('K33',nx.complete_bipartite_graph(3,3)),('prism',nx.circular_ladder_graph(3)),('K4',nx.complete_graph(4))):
    A0=nx.convert_node_labels_to_integers(A0); p=A0.number_of_nodes(); n=6*p
    res={}
    for t in range(60 if p==6 else 30):
        port={w:list(A0.edges(w)) for w in A0}
        squares=[]; M=[]
        slot={}
        for w in A0:
            nb=list(A0[w]); rng.shuffle(nb)
            for i,v in enumerate(nb): slot[(w,v)]=(6*w+2*i,6*w+2*i+1)
            M+=[(6*w+1,6*w+2),(6*w+3,6*w+4),(6*w+5,6*w)]
        for u,v in A0.edges():
            a,b=slot[(u,v)]; c,d=slot[(v,u)]
            if rng.random()<0.5: c,d=d,c
            squares.append((a,b,c,d))
        if not subtour(n,squares,M): continue
        h3,h4,th=check_core(n,squares,M,rng,False,st)
        key=(h3,h4,round(th,6)); res[key]=res.get(key,0)+1
        if h3 and th>0.5+1e-9 and 'ex' not in st: st['ex']=(name,squares,M)
    print(name,'trail-graph cores: (H3, 4-conn, theta*) -> count',res, flush=True)
print(st)
