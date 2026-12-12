# Brute-force check of step_mgf, desc_mgf, theoremL (finite N,M) against exact enumeration.
import itertools, math
phi=(1+5**.5)/2
def layers(N,M):
    for d in itertools.product(itertools.product(range(N),range(M)),repeat=N):
        for s in itertools.product(range(N),repeat=M):
            yield d,s
def step(om,S):
    d,s=om; SF,SM=S
    return (frozenset(j for j in range(len(d)) if d[j][0] in SF or d[j][1] in SM),
            frozenset(j for j in range(len(s)) if s[j] in SF))
def w(N,M):
    rp=M/N*phi; wF=min(1,rp); return wF,wF/rp
def X(N,M,S):
    wF,wM=w(N,M); return wF*len(S[0])+wM*len(S[1])
g=lambda x: phi*(math.exp(x)-1)
worst=0
for N,M in [(1,1),(2,1),(1,2),(2,2),(3,1),(1,3),(2,3),(3,2)]:
    L=list(layers(N,M)); nL=len(L)
    subsets=[(frozenset(a),frozenset(b)) for a in itertools.chain.from_iterable(itertools.combinations(range(N),k) for k in range(N+1)) for b in itertools.chain.from_iterable(itertools.combinations(range(M),k) for k in range(M+1))]
    # step_mgf
    for S in subsets:
        for th in (0.1,0.5,1.0,2.0):
            lhs=sum(math.exp(th*X(N,M,step(o,S))) for o in L); rhs=nL*math.exp(g(th)*X(N,M,S))
            worst=max(worst,lhs/rhs); assert lhs<=rhs*(1+1e-12),(N,M,S,th)
    # Theorem L, t=1,2 (nL^t pedigrees; t=2 only when small)
    full=(frozenset(range(N)),frozenset(range(M)))
    c0=1-phi/2; Xf=phi*min(N,phi*M)
    for t in (1,2):
        if nL**t>200000: continue
        cnt=0; tot=0
        for oms in itertools.product(L,repeat=t):
            tot+=1; ok=False
            for a in [(frozenset([i]),frozenset()) for i in range(N)]+[(frozenset(),frozenset([j])) for j in range(M)]:
                S=a
                for o in oms: S=step(o,S)
                if S==full: ok=True;break
            cnt+=ok
        bound=(N+M)*math.exp(1-c0*phi**(-t)*Xf)
        print(N,M,t,"P=%.4f"%(cnt/tot),"bound=%.3f"%bound,"bound>=P:",bound>=cnt/tot)
print("max ratio lhs/rhs in step_mgf:",worst)
