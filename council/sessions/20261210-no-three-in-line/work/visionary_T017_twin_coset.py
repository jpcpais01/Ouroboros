# VISIONARY T017: search the q=2 twin for "coset" solutions S = R + H, H = {(a, phi(a)) : deg a < k-1}, phi linear, |R| = 4
# (the shape of the k=4 SAT solution, whose translation stabilizer is such an H). usage: python3 ... k trials seed
import sys, random, itertools, numpy as np
k=int(sys.argv[1]); T=int(sys.argv[2]); random.seed(int(sys.argv[3])); n=2**k
def clmul_np(a,b):
    r=np.zeros_like(a)
    for i in range(k+1):
        r^=np.where((b>>i)&1, a<<i, 0)
    return r
def nothree(P):
    P=np.array(P,dtype=np.int64); m=len(P)
    I,J,K=np.array(list(itertools.combinations(range(m),3))).T
    d=clmul_np(P[J,0]^P[I,0],P[K,1]^P[I,1])^clmul_np(P[J,1]^P[I,1],P[K,0]^P[I,0])
    return int((d==0).sum())
def span(vecs):
    S={0}
    for v in vecs: S|={s^v for s in S}
    return S
found=0
for t in range(T):
    basis=[random.randrange(1,n) for _ in range(k-1)]
    phi=lambda a: (lambda r: r)(eval_phi(a))
    def eval_phi(a):
        r=0
        for i in range(k-1):
            if (a>>i)&1: r^=basis[i]
        return r
    B=span(basis)
    if len(B)!=n//2: continue
    A=set(range(n//2))
    inA=[x for x in range(n) if x in A]; outA=[x for x in range(n) if x not in A]
    inB=sorted(B); outB=[x for x in range(n) if x not in B]
    r1=random.sample(inA,2)+random.sample(outA,2); r2=random.sample(inB,2)+random.sample(outB,2); random.shuffle(r2)
    S=set()
    for (x0,y0) in zip(r1,r2):
        for a in range(n//2): S.add((x0^a, y0^eval_phi(a)))
    if len(S)!=2*n: continue
    rows=np.bincount([y for x,y in S],minlength=n); cols=np.bincount([x for x,y in S],minlength=n)
    if rows.max()!=2 or cols.max()!=2: continue
    b=nothree(sorted(S))
    if b==0:
        found+=1; print("FOUND k=",k,"trial",t,"S=",sorted(S)); break
print("k",k,"trials",T,"found",found)
