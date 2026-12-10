# Split Phi(S) = sum_d phi(d) N_d(S) into moduli d <= sqrt(2n) (pigeonhole range) and d > sqrt(2n);
# compare with the exact uniform-2-regular expectation of each part, and report max non-axis gcd.
import sys, math
from math import gcd, comb, isqrt
from sympy import totient
def load(fn):
    return [tuple(map(int,l.split())) for l in open(fn) if l.strip()]
def split_set(S, n):
    D0 = isqrt(2*n)
    lo=hi=0; G=0
    for i in range(len(S)):
        for j in range(i+1,len(S)):
            dx=abs(S[i][0]-S[j][0]); dy=abs(S[i][1]-S[j][1])
            if dx==0 or dy==0: continue
            g=gcd(dx,dy); G=max(G,g)
            # sum_{d|g, d>=2} phi(d) = g-1 ; split by d<=D0
            for d in range(2,g+1):
                if g%d==0:
                    if d<=D0: lo+=int(totient(d))
                    else: hi+=int(totient(d))
    return lo,hi,G
def split_E(n):
    D0=isqrt(2*n); lo=hi=0.0
    q=(comb(2*n,2)-2*n)/(2*comb(n,2)**2)
    for dx in range(1,n):
        for dy in range(1,n):
            g=gcd(dx,dy); c=2*(n-dx)*(n-dy)*q
            for d in range(2,g+1):
                if g%d==0:
                    if d<=D0: lo+=c*int(totient(d))
                    else: hi+=c*int(totient(d))
    return lo,hi
if __name__=='__main__':
    n=int(sys.argv[1]); fn=sys.argv[2]
    S=load(fn); assert len(S)==2*n
    from collections import Counter
    assert all(v==2 for v in Counter(x for x,y in S).values()) and all(v==2 for v in Counter(y for x,y in S).values())
    lo,hi,G=split_set(S,n); Elo,Ehi=split_E(n)
    print(f"n={n} sqrt(2n)={math.sqrt(2*n):.2f}  set: Phi_lo={lo} Phi_hi={hi} maxgcd={G} | E: lo={Elo:.1f} hi={Ehi:.1f} | lo/Elo={lo/Elo:.3f} hi/Ehi={hi/Ehi:.3f}")
