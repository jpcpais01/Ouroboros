# Lemma P check: for prime p, pi(x)=a x mod p on {0..p-1}; choose a maximizing lambda_1 (sup norm) of
# Lambda_a={(u,v): v=a u mod p}; report max gcd over all pairs vs the bound p/lambda_1 and 2*sqrt(p);
# also the pigeonhole lower bound for permutations (largest d with d^2<n) and random-permutation max gcd.
import sys, random
from math import gcd, isqrt, sqrt
def lam1(p,a):
    best=p
    for u in range(1,p):
        v=(a*u)%p; v=min(v,p-v); m=max(u,v)
        if m<best: best=m
        if u>=best: break
    return best
def maxgcd(pts):
    G=1
    for i in range(len(pts)):
        xi,yi=pts[i]
        for j in range(i+1,len(pts)):
            g=gcd(abs(pts[j][0]-xi),abs(pts[j][1]-yi))
            if g>G: G=g
    return G
for p in [31,61,101,211,401,601]:
    a=max(range(2,p-1), key=lambda a: lam1(p,a)); L=lam1(p,a)
    pts=[(x,(a*x)%p) for x in range(p)]
    G=maxgcd(pts)
    perm=list(range(p)); random.seed(1); random.shuffle(perm)
    Gr=maxgcd([(x,perm[x]) for x in range(p)])
    print(f"p={p} a={a} lambda1={L} maxgcd_affine={G} bound p/lambda1={p/L:.1f} 2sqrt(p)={2*sqrt(p):.1f} | pigeonhole LB={isqrt(p-1)} | random perm maxgcd={Gr}")
