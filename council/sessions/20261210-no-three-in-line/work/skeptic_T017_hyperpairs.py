# SKEPTIC T017: two modular hyperbolas H_k={(x,<k/x>): 1<=x<=p-1} on the grid {1..p-1}^2 (HERETIC D-044 class).
# Mechanism: H_k is symmetric under (x,y)->(y,x), so each integer anti-diagonal x+y=s holds 0 or 2 points of H_k
# (1 if x=y). If both hyperbolas meet the same anti-diagonal s, that line holds >=3 points.
# Prediction (Theorem H): Q = #{(x1,x2): x1+<k1/x1> = x2+<k2/x2>} = (2/3)p + o(p);
# shared anti-diagonals L_anti >= Q/4 - 2 ~ p/6. Same for diagonals x-y=d by the symmetry (x,y)->(p-y,p-x).
import numpy as np, random, sys
def primes(N):
    s=np.ones(N+1,bool); s[:2]=False
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=False
    return [int(i) for i in np.nonzero(s)[0]]
def stats(p,k1,k2):
    x=np.arange(1,p)
    inv=np.array([pow(int(t),p-2,p) for t in x])
    y1=(k1*inv)%p; y2=(k2*inv)%p
    A1=np.bincount(x+y1,minlength=2*p); A2=np.bincount(x+y2,minlength=2*p)
    D1=np.bincount(x-y1+p,minlength=2*p); D2=np.bincount(x-y2+p,minlength=2*p)
    Q=int((A1*A2).sum()); La=int(((A1>0)&(A2>0)).sum()); Ld=int(((D1>0)&(D2>0)).sum())
    Qd=int((D1*D2).sum())
    return Q,Qd,La,Ld
random.seed(1)
print("all pairs k1<k2, small p: min over pairs of shared anti-diagonals L_a, shared diagonals L_d, and L_a+L_d")
for p in primes(140)[3:]:
    best=None; zero=0
    for k1 in range(1,p):
        for k2 in range(k1+1,p):
            Q,Qd,La,Ld=stats(p,k1,k2)
            if La+Ld==0: zero+=1
            if best is None or La+Ld<best[0]: best=(La+Ld,La,Ld,k1,k2)
    print(f"p={p:4d} min(La+Ld)={best[0]:3d} (La={best[1]},Ld={best[2]} at k={best[3]},{best[4]})  p/3={p/3:6.1f}  #pairs with La+Ld=0: {zero}")
    sys.stdout.flush()
print("\nrandom pairs, larger p: Q/p (pred 2/3), La/p (pred ~1/6), min La/p over sample")
for p in [211,503,1009,2003,4001,8009]:
    qs=[];las=[];lds=[]
    for _ in range(40):
        k1,k2=random.sample(range(1,p),2)
        Q,Qd,La,Ld=stats(p,k1,k2); qs.append(Q/p); las.append(La/p); lds.append(Ld/p)
    print(f"p={p:5d} Q/p mean {np.mean(qs):.4f} [min {min(qs):.4f}, max {max(qs):.4f}]  La/p mean {np.mean(las):.4f} min {min(las):.4f}  Ld/p mean {np.mean(lds):.4f} min {min(lds):.4f}")
