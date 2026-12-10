"""ARCHITECT, idea round 2: kill test for the Extension-Deficit Lemma X.
For a 2n no-three-in-line S (Flammenkamp 1997 database) and every cell g not in S:
  t(g) = number of NON-AXIS lines through g carrying two points of S (= S-pairs collinear with g).
Reports the mean mu and the lower tail #{t<=j}, against Poisson(mu) and against a random 2-regular baseline
(union of two random permutations with sigma(y)!=tau(y); for it we count collinear pairs C(m,2) per line).
Second test: A = S minus K, |K| = k = floor(n/4) random; deficient grid R x C; free cells of A in R x C
(cells u with A+{u} no-three).  X(k) predicts |free| < k for large n; on real solutions |free| >= k (the holes K);
we report the SURPLUS |free| - k and the free fraction of (R x C) minus K.
Usage: python3 -I architect_T_idea2_saturation.py /path/to/known_solutions"""
import sys, random, math
from math import gcd
from collections import defaultdict
AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,."
def decode(l):
    n=(len(l)-1)//2
    return n,[(AL.index(l[1+i]),i//2) for i in range(2*n)]
def dirkey(dx,dy):
    g=gcd(abs(dx),abs(dy)); dx//=g; dy//=g
    if dy<0 or (dy==0 and dx<0): dx,dy=-dx,-dy
    return dx,dy
def cell_pairs(n,P):
    """for each cell g: list of index-pairs of P collinear with g on non-axis lines (all pairs on each line)"""
    Pset=set(P); out={}
    for gx in range(n):
        for gy in range(n):
            if (gx,gy) in Pset: continue
            d=defaultdict(list)
            for i,(x,y) in enumerate(P):
                dx,dy=x-gx,y-gy
                if dx==0 or dy==0: continue
                d[dirkey(dx,dy)].append(i)
            prs=[]
            for v in d.values():
                for a in range(len(v)):
                    for b in range(a+1,len(v)): prs.append((v[a],v[b]))
            out[(gx,gy)]=prs
    return out
def tail_stats(n,P):
    cp=cell_pairs(n,P); ts=[len(v) for v in cp.values()]
    mu=sum(ts)/len(ts)
    return mu,[sum(1 for t in ts if t<=j)/len(ts) for j in range(3)],cp
def poisson_cdf(mu,j): return sum(math.exp(-mu)*mu**i/math.factorial(i) for i in range(j+1))
def random2reg(n,rng):
    while True:
        s=list(range(n)); t=list(range(n)); rng.shuffle(s); rng.shuffle(t)
        if all(s[y]!=t[y] for y in range(n)): return [(s[y],y) for y in range(n)]+[(t[y],y) for y in range(n)]
def surplus(n,P,cp,k,rng):
    K=set(rng.sample(range(len(P)),k))
    A=[P[i] for i in range(len(P)) if i not in K]
    rc=defaultdict(int); cc=defaultdict(int)
    for x,y in A: rc[y]+=1; cc[x]+=1
    R=[y for y in range(n) if rc[y]<2]; C=[x for x in range(n) if cc[x]<2]
    Aset=set(A); Kcells={P[i] for i in K}; free=0; extra=0
    for y in R:
        for x in C:
            g=(x,y)
            if g in Aset: continue
            if g in Kcells: free+=1; continue
            if all((a in K) or (b in K) for a,b in cp[g]): free+=1; extra+=1
    return free-k, extra/max(1,len(R)*len(C)-k), len(R)*len(C)
if __name__=="__main__":
    rng=random.Random(20261210)
    lines=open(sys.argv[1],encoding='latin-1').read().split()
    by=defaultdict(list)
    for l in lines:
        n,P=decode(l); by[n].append(P)
    print(" n  #cfg |  mu(sol)  P(t=0)  P(t<=1)  P(t<=2) | Poisson P(t=0) P(t<=1) | mu(rnd) P(t=0)rnd P(t<=1)rnd | surplus(k=n/4) mean,max  free-frac extra")
    for n in [10,12,14,16,18,20,24,28,32,36,40,44,48,52]:
        cfgs=by.get(n,[])
        if not cfgs: continue
        sample=rng.sample(cfgs,min(4,len(cfgs)))
        MU=0;T=[0,0,0];SUR=[];FR=[]
        for P in sample:
            mu,tl,cp=tail_stats(n,P); MU+=mu; T=[T[j]+tl[j] for j in range(3)]
            for _ in range(5):
                s,f,_=surplus(n,P,cp,n//4,rng); SUR.append(s); FR.append(f)
        m=len(sample); MU/=m; T=[x/m for x in T]
        rmu=0;rT=[0,0]
        for _ in range(3):
            mu,tl,_=tail_stats(n,random2reg(n,rng)); rmu+=mu/3; rT=[rT[0]+tl[0]/3,rT[1]+tl[1]/3]
        print(f"{n:3d} {m:4d} | {MU:7.2f} {T[0]:7.4f} {T[1]:8.4f} {T[2]:8.4f} | {poisson_cdf(MU,0):9.5f} {poisson_cdf(MU,1):8.5f} | {rmu:7.2f} {rT[0]:9.4f} {rT[1]:10.4f} | {sum(SUR)/len(SUR):6.2f} {max(SUR):3d}  {sum(FR)/len(FR):.5f}",flush=True)
