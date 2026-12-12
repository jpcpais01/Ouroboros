# brute-force check of the Lean statements in lean/Ouroboros/Bees/Layer.lean at small (N,M)
import itertools, math, random
phi=(1+5**.5)/2
def check(N,M,SF,SM):
    pairs=[(m,f) for m in range(N) for f in range(M)]
    cnt={}; tot=0; mgf={}
    wF=min(1,phi*M/N); wM=min(1,N/(phi*M)); th=0.9
    S=0.0
    for d in itertools.product(pairs,repeat=N):
        A=frozenset(i for i,(m,f) in enumerate(d) if m in SF or f in SM)
        for s in itertools.product(range(N),repeat=M):
            B=frozenset(j for j,m in enumerate(s) if m in SF)
            cnt[(A,B)]=cnt.get((A,B),0)+1; tot+=1
            S+=math.exp(th*(wF*len(A)+wM*len(B)))
    sF,sM=len(SF),len(SM); c=N*M-(N-sF)*(M-sM)
    ok=all(v==c**len(A)*(N*M-c)**(N-len(A))*sF**len(B)*(N-sF)**(M-len(B)) for (A,B),v in cnt.items())
    # also formula for absent (A,B) with zero count
    zero_ok=True
    for a in range(N+1):
        for b in range(M+1):
            for A in itertools.combinations(range(N),a):
                for B in itertools.combinations(range(M),b):
                    f=c**a*(N*M-c)**(N-a)*sF**b*(N-sF)**(M-b)
                    if cnt.get((frozenset(A),frozenset(B)),0)!=f: zero_ok=False
    bound=tot*math.exp(phi*(math.exp(th)-1)*(wF*sF+wM*sM))
    exact=(N*M+c*(math.exp(th*wF)-1))**N*(N+sF*(math.exp(th*wM)-1))**M
    return ok,zero_ok,tot==(N*M)**N*N**M,S<=bound,abs(S-exact)/exact,S/bound
for N,M in [(2,2),(3,2),(2,3),(3,3)]:
    for SF in [frozenset(),frozenset([0]),frozenset(range(N))]:
        for SM in [frozenset(),frozenset([0]),frozenset(range(M))]:
            print(N,M,len(SF),len(SM),check(N,M,SF,SM))
