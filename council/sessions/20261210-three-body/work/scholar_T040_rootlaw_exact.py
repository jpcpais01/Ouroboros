"""Scholar T040: exact count behind Conjecture R in the model (n_s grading), via Corollary S.
For each primitive necklace alpha of positive integers with digit sum m: h = prod [[a,1],[1,0]],
phi(h) = (h mod 2, det h); e = order of phi(h) in GL(2,F2) x {+-1}; n_s = e*m;
reversible iff reversed alpha is a rotation of alpha.  |H| = e * (2 if reversible else 1).
Counts by m (digit sum) per type; growth per unit m should be 2 (non-palindromic) or sqrt2 (palindromic),
hence per unit n_s: 2^(1/|H|).  Number of PGamma(2) classes per alpha = 12/|H| (constant factor)."""
import itertools, collections, math

def compositions(m):
    # all compositions of m
    for cuts in itertools.product([0,1], repeat=m-1):
        comp=[]; c=1
        for b in cuts:
            if b: comp.append(c); c=1
            else: c+=1
        comp.append(c); yield tuple(comp)

def canon(t):
    return min(t[i:]+t[:i] for i in range(len(t)))

def primitive(t):
    k=len(t)
    for d in range(1,k):
        if k%d==0 and t==t[d:]+t[:d]: return False
    return True

def phi(t):
    a,b,c,d=1,0,0,1; det=1
    for x in t:
        a,b,c,d=(a*x+b)%2,a%2,(c*x+d)%2,c%2
        det=-det
    return ((a,b,c,d),det)

def order(g):
    M,det=g; e=1; A=M; D=det
    def mul(P,Q): return ((P[0]*Q[0]+P[1]*Q[2])%2,(P[0]*Q[1]+P[1]*Q[3])%2,(P[2]*Q[0]+P[3]*Q[2])%2,(P[2]*Q[1]+P[3]*Q[3])%2)
    while not (A==(1,0,0,1) and D==1):
        A=mul(A,M); D*=det; e+=1
    return e

M=int(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 20
cnt=collections.defaultdict(lambda: collections.Counter())
for m in range(1,M+1):
    for t in compositions(m):
        if t!=canon(t) or not primitive(t): continue
        e=order(phi(t))
        rev = canon(t[::-1])==t
        cnt[(e,rev)][m]+=1
print("type (e,rev) |H| : counts by digit sum m = 1..%d"%M)
for key in sorted(cnt):
    e,rev=key; H=e*(2 if rev else 1)
    row=[cnt[key][m] for m in range(1,M+1)]
    # growth per unit m over last 4 (same-parity-safe) values
    def rate(m1,m2):
        s1=sum(cnt[key][m] for m in range(m1-3,m1+1)); s2=sum(cnt[key][m] for m in range(m2-3,m2+1))
        return (s2/s1)**(1/(m2-m1)) if s1>0 and s2>0 else float('nan')
    r=rate(M-4,M)
    print(f"e={e} rev={rev} |H|={H:2d}  per-m growth {r:.3f} -> per-n_s exponent log2(r)/e = {math.log2(r)/e if r==r else float('nan'):.3f}  (pred 1/|H| = {1/H:.3f})")
    print("   ", row)
