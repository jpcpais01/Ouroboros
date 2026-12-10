"""VISIONARY: modular (PSL(2,Z)) conjugacy invariants of the Suvakov-Dmitrasinovic orbit classes.
For hyperbolic M in Gamma(2) (shape loop, a->x, b->y^-1), compute the cyclic exponent sequence (a1..a2n) of the
R/L factorization of its PSL(2,Z)-class (via the periodic continued fraction of the attracting fixed point),
primitive root order m (M = g^m), and the symmetry of the necklace: reversal (~ M^-1, time reversal up to relabeling),
odd shift (~ J M J, mirror up to relabeling)."""
import math, sys
sys.path.insert(0,'/home/user/Ouroboros/council/sessions/20261210-three-body/work')
from visionary_T002_modular import data, expand, reduce_cyc, mat
from math import isqrt
def cf_period(M):
    a,b=M[0]; c,d=M[1]
    t=a+d
    if t<0: a,b,c,d=-a,-b,-c,-d; t=-t
    # fixed points of z->(az+b)/(cz+d): c z^2 + (d-a) z - b = 0 ; z=(a-d +- sqrt(t^2-4))/(2c)
    D=t*t-4
    # quadratic irrational (P+sqrt(D))/Q with Q | D-P^2
    P=a-d; Q=2*c
    if Q<0: P,Q=-P,-Q  # take the other root sign: (P+sqrtD)/Q with Q>0 is a fixed point too (the + root with sign fix)
    # normalize so Q | D - P^2
    if (D-P*P)%Q!=0:
        P*=abs(Q); D*=Q*Q; Q*=abs(Q)
    seen={}; seq=[]; r=isqrt(D)
    assert r*r!=D
    for i in range(100000):
        key=(P,Q)
        if key in seen: return seq[seen[key]:]
        seen[key]=i
        q=(P+r)//Q if Q>0 else (P+r+1)//Q
        seq.append(q)
        P2=q*Q-P; Q2=(D-P2*P2)//Q; P,Q=P2,Q2
def necklace(seq):
    if len(seq)%2: seq=seq+seq
    n=len(seq)
    rots=[tuple(seq[i:]+seq[:i]) for i in range(0,n,2)]
    return min(rots)
def prim(seq):
    n=len(seq)
    for p in range(2,n+1,2):
        if n%p==0 and seq==seq[:p]*(n//p): return n//p
    return 1
for name,p1,p2,T,w,E in data:
    ww=reduce_cyc(expand(w)); M=mat(ww)
    s=cf_period([list(r) for r in M]); 
    if len(s)%2: s=s+s
    base=s[:len(s)//prim(s)]
    G=[[1,0],[0,1]]
    for i,e in enumerate(base):
        E_=[[1,e],[0,1]] if i%2==0 else [[1,0],[e,1]]
        G=[[G[0][0]*E_[0][0]+G[0][1]*E_[1][0],G[0][0]*E_[0][1]+G[0][1]*E_[1][1]],[G[1][0]*E_[0][0]+G[1][1]*E_[1][0],G[1][0]*E_[0][1]+G[1][1]*E_[1][1]]]
    tg=G[0][0]+G[1][1]; trM=abs(M[0][0]+M[1][1])
    # power m with tr(g^m)=trM (Chebyshev recursion)
    t0,t1,m=2,tg,1
    while t1<trM: t0,t1,m=t1,tg*t1-t0,m+1
    assert t1==trM, (name,tg,trM)
    neck=necklace(base)
    rev=necklace(list(reversed(base)))
    sh=necklace(base[1:]+base[:1]) if len(base)>1 else neck
    shrev=necklace(list(reversed(base[1:]+base[:1])))
    tr=abs(M[0][0]+M[1][1])
    print(f"{name:20s} tr={tr:<12d} m={m} tr(root)={tg} root-ell={2*math.acosh(tg/2):.4f} root={neck}  rev-sym={rev==neck} mirror(oddshift)-sym={sh==neck} rev+mirror={shrev==neck}")
