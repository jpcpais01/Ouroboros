# SCHOLAR T019: check rep(s) = liminf r(n,s)/n (Bugeaud-Kim def) for a few Sturmian words.
# s_n = floor((n+1)th+rho) - floor(n th + rho), n>=1 (BK Thm 3.1 convention).
# r(n) = n + min{t : the factor starting at t (0-indexed) of length n occurs starting before t}.
from fractions import Fraction as F
import math, sys
def cf_value(pre, per, terms=60):
    cf = list(pre) + list(per)*terms
    x = F(0)
    for a in reversed(cf): x = 1/(a + x) if x or a else 0
    return x
def word(th, rho, N):
    return ''.join(str(math.floor((n+1)*th+rho) - math.floor(n*th+rho)) for n in range(1, N+1))
def lpf(s):
    N=len(s); out=[0]*N; L=0
    for t in range(1,N):
        L=max(L-1,0)
        while t+L<N and s.find(s[t:t+L+1],0,t+L) != -1: L+=1
        out[t]=L
    return out
def rep_profile(s, nmin, nmax):
    lp=lpf(s); N=len(s)
    first={}  # min t with lpf>=n
    best=[None]*(nmax+1); cur=None
    # compute min t for each n: scan t ascending, assign for n<=lp[t] not yet set
    filled=0
    for t in range(1,N):
        while filled < lp[t]:
            filled+=1
            if filled<=nmax: best[filled]=t
    vals=[(n+best[n])/n for n in range(nmin,nmax+1) if best[n] is not None]
    return min(vals), len(vals)
N=int(sys.argv[1]) if len(sys.argv)>1 else 12000
cases=[("BK example [0;(2,1,1)] rho=1/3", cf_value([],[2,1,1]), F(1,3)),
       ("Heretic d=7 [0;1,10,(2,1,1)] rho=13/20", cf_value([1,10],[2,1,1]), F(13,20)),
       ("Fibonacci-slope [0;(1)] rho=0", cf_value([],[1]) , F(0)),]
for name,th,rho in cases:
    s=word(th,rho,N)
    m,k=rep_profile(s,200,N//3)
    print(f"{name}: slope~{float(th):.6f}  min_(200<=n<=N/3) r(n)/n = {m:.6f}  (N={N}, {k} n-values)")
print("sqrt(10)-3/2 =", math.sqrt(10)-1.5, "; d=7 needs rep >", (0.0+(lambda k:k/(k-1))(float(cf_value([1,10],[2,1,1]))*math.log2(7))))
