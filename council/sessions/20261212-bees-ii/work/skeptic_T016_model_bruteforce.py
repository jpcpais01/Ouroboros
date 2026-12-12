# Independent brute force of the haplodiploid pedigree model, to audit Pedigree.lean / Lower.lean.
# Model: generations 0..t. Every generation has N females, M males. A female of generation g>=1 picks
# (mother in F_{g-1}, father in M_{g-1}) uniformly; a male of generation g>=1 picks a mother in F_{g-1}.
# Written BACKWARD (ancestor sets of present individuals), independent of the forward `desc` of Lean.
# probUA = P(some generation-0 individual is an ancestor of every generation-t individual).
import itertools, sys, random
from fractions import Fraction

def layers(N,M):
    fem=list(itertools.product(range(N),range(M)))   # (mother,father) of a female
    for f in itertools.product(fem,repeat=N):
        for m in itertools.product(range(N),repeat=M):
            yield (f,m)

def exact(N,M,t):
    L=list(layers(N,M))
    # backward: anc[x] = bitmask over generation-0 individuals (bits 0..N-1 females, N..N+M-1 males)
    base=[1<<i for i in range(N)]+[1<<(N+j) for j in range(M)]
    cnt=0
    for ped in itertools.product(L,repeat=t):
        cur=base[:]                      # ancestors (in gen 0) of each individual of the current generation
        for (f,m) in ped:                # layer k produces generation k+1 from generation k
            new=[]
            for i in range(N):
                mo,fa=f[i]; new.append(cur[mo]|cur[N+fa])
            for j in range(M):
                new.append(cur[m[j]])
            cur=new
        # also include the individual itself? an individual is its own ancestor only in generation 0 (t=0)
        common=(1<<(N+M))-1
        for x in cur: common&=x
        if common: cnt+=1
    return Fraction(cnt,len(L)**t)

def mc(N,M,t,n=200000,seed=1):
    rnd=random.Random(seed); hit=0
    base=[1<<i for i in range(N)]+[1<<(N+j) for j in range(M)]
    for _ in range(n):
        cur=base[:]
        for _ in range(t):
            new=[]
            for i in range(N):
                new.append(cur[rnd.randrange(N)]|cur[N+rnd.randrange(M)])
            for j in range(M):
                new.append(cur[rnd.randrange(N)])
            cur=new
        common=(1<<(N+M))-1
        for x in cur: common&=x
        hit+= (common!=0)
    return hit/n

if __name__=="__main__":
    cases=[(1,1,1),(1,1,2),(2,1,1),(2,1,2),(2,1,3),(1,2,1),(1,2,2),(2,2,1),(2,2,2),(3,1,1),(3,1,2),(2,3,1),(3,2,1),(3,1,3),(2,2,3),(3,3,1)]
    for N,M,t in cases:
        if len(list(layers(N,M)))**t>3_000_000: print("skip",N,M,t); continue
        e=exact(N,M,t); m=mc(N,M,t)
        print(f"N={N} M={M} t={t} exact={e} ={float(e):.5f}  MC={m:.5f}  |diff|={abs(float(e)-m):.4f}")
