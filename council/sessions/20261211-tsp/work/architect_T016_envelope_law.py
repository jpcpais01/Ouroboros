"""ARCHITECT T016: the harmonic law for the envelope family E(l1,l2,l3), with an explicit optimal tour law and cost.
Claim: rho_CV(E) = 1 + 1/(3+2H), H = 1/l1+1/l2+1/l3  (l_i = number of 1-edges on path i).
 (1) UPPER (exact, Fractions): explicit law on tours, marginals == rho*x on EVERY edge.
 (2) LOWER (exact, brute force over {0,1,2}^E): min cost connected Eulerian spanning multigraph == 4+2H
     for c = 1/l_k on path-k edges, H-1/l_k on the triangle edge opposite path k;  c(x) = 3+2H.
 (3) x is LP-optimal for the closure of c (float LP over all cuts), so rho_T = rho_CV at these points.
"""
import itertools, sys
from fractions import Fraction as Fr

def build(ls):
    # vertices: ('p',k,m) m=0..l_k ; A_k=('p',k,0), B_k=('p',k,l_k)
    V=[('p',k,m) for k in range(3) for m in range(ls[k]+1)]
    idx={v:i for i,v in enumerate(V)}
    E=[];x=[];name=[]
    for k in range(3):
        for m in range(1,ls[k]+1):
            E.append((idx[('p',k,m-1)],idx[('p',k,m)]));x.append(Fr(1));name.append(('path',k,m))
    for side,pos in (('A',lambda k:0),('B',lambda k:ls[k])):
        for k in range(3):
            i,j=[t for t in range(3) if t!=k]
            E.append((idx[('p',i,pos(i))],idx[('p',j,pos(j))]));x.append(Fr(1,2));name.append((side,k))  # edge opposite k
    return V,E,x,name

def is_tour(n,E,mult):
    deg=[0]*n;adj=[[] for _ in range(n)]
    for (u,v),m in zip(E,mult):
        if m:
            deg[u]+=m;deg[v]+=m;adj[u].append(v);adj[v].append(u)
    if any(d%2 or d==0 for d in deg):return False
    seen={0};st=[0]
    while st:
        a=st.pop()
        for b in adj[a]:
            if b not in seen:seen.add(b);st.append(b)
    return len(seen)==n

def law(ls):
    V,E,x,name=build(ls);n=len(V);pos={nm:i for i,nm in enumerate(name)}
    H=sum(Fr(1,l) for l in ls);eps=1/(3+2*H);tours=[]
    for k in range(3):
        i,j=[t for t in range(3) if t!=k]
        def base():
            mult=[0]*len(E)
            for t in (i,j):
                for m in range(1,ls[t]+1):mult[pos[('path',t,m)]]=1
            for m in range(1,ls[k]+1):mult[pos[('path',k,m)]]=2
            return mult
        for m in range(1,ls[k]+1):            # A_k^m: skip edge m of path k, both triangles go through k
            mult=base();mult[pos[('path',k,m)]]=0
            for s in 'AB':
                mult[pos[(s,i)]]=1;mult[pos[(s,j)]]=1   # edges at k are those opposite i and opposite j
            tours.append((eps/ls[k],mult))
        for s,o in (('A','B'),('B','A')):     # B_k^s: path k fully doubled, triangle s through k, other direct
            mult=base();mult[pos[(s,i)]]=1;mult[pos[(s,j)]]=1;mult[pos[(o,k)]]=1
            tours.append((eps/ls[k],mult))
    assert sum(p for p,_ in tours)==1,sum(p for p,_ in tours)
    assert all(is_tour(n,E,m) for _,m in tours)
    assert all(max(m[e] for e in range(len(E)) if x[e]==Fr(1,2))<=1 for _,m in tours)  # inside 2x
    marg=[sum(p*m[e] for p,m in tours) for e in range(len(E))]
    ok=all(marg[e]==(1+eps)*x[e] for e in range(len(E)))
    return H,eps,ok,len(tours)

def lower(ls):
    V,E,x,name=build(ls);n=len(V);H=sum(Fr(1,l) for l in ls)
    c=[Fr(1,ls[nm[1]]) if nm[0]=='path' else H-Fr(1,ls[nm[1]]) for nm in name]
    best=None;cnt=0
    for mult in itertools.product((0,1,2),repeat=len(E)):
        if is_tour(n,E,mult):
            cnt+=1;v=sum(ci*m for ci,m in zip(c,mult))
            if best is None or v<best:best=v
    cx=sum(ci*xi for ci,xi in zip(c,x))
    return best,cx,cnt,c,(V,E,x)

def lp_opt(ls,c):
    import numpy as np
    from scipy.optimize import linprog
    V,E,x,name=build(ls);n=len(V)
    INF=10**9;d=[[INF]*n for _ in range(n)]
    for i in range(n):d[i][i]=0
    for (u,v),ci in zip(E,c):d[u][v]=d[v][u]=min(d[u][v],float(ci))
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k]+d[k][j]<d[i][j]:d[i][j]=d[i][k]+d[k][j]
    pairs=[(i,j) for i in range(n) for j in range(i+1,n)];pi={p:t for t,p in enumerate(pairs)}
    cost=[d[i][j] for i,j in pairs]
    Aeq=np.zeros((n,len(pairs)));
    for (i,j),t in pi.items():Aeq[i,t]=1;Aeq[j,t]=1
    Aub=[];
    for mask in range(1,2**(n-1)):
        S=[i for i in range(n-1) if mask>>i&1]
        if len(S)<2 or len(S)>n-2:continue
        row=np.zeros(len(pairs));Sset=set(S)
        for (i,j),t in pi.items():
            if (i in Sset)!=(j in Sset):row[t]=-1
        Aub.append(row)
    r=linprog(cost,A_ub=np.array(Aub),b_ub=-2*np.ones(len(Aub)),A_eq=Aeq,b_eq=2*np.ones(n),bounds=(0,1),method='highs')
    return r.fun

if __name__=='__main__':
    print('(1) UPPER: explicit law, exact marginals == (1+eps) x on every edge, all tours inside 2x')
    bad=0;tot=0
    for ls in itertools.product(range(1,9),repeat=3):
        H,eps,ok,nt=law(ls);tot+=1;bad+=(not ok)
    print(f'   {tot} triples l in [1,8]^3: failures = {bad}')
    for ls in [(1,1,1),(1,1,2),(2,2,2),(1,2,4),(3,4,5),(1,1,5)]:
        H,eps,ok,nt=law(ls);print(f'   l={ls}: rho=1+eps={1+eps}  tours={nt}  marginals_ok={ok}')
    print('(2) LOWER: brute force over {0,1,2}^E')
    for ls in [(1,1,1),(1,1,2),(1,2,2),(2,2,2),(1,1,3),(1,2,3),(1,1,4),(2,2,3),(1,3,3)]:
        if 6+sum(ls)>13:continue
        best,cx,cnt,c,_=lower(ls);H=sum(Fr(1,l) for l in ls)
        lpv=lp_opt(ls,c) if sum(ls)+3<=10 else None
        print(f'   l={ls}: tours={cnt}  min cost={best}  4+2H={4+2*H}  c(x)={cx}  ratio={best/cx}  formula={1+1/(3+2*H)}  equal={best==4+2*H and cx==3+2*H}  LP(closure c)={lpv}')
