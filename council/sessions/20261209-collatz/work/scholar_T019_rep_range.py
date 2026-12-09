# SCHOLAR T019: does the n-range used for min r(n)/n matter? Locate the dips of r(n)/n for
# slope [0;1,10,(2,1,1)] at Heretic's intercept (his u_k from k=0 with rho=13/20 = BK rho 13/20 - theta).
import sys, math, time
NARG=int(sys.argv[1]) if len(sys.argv)>1 else 30000
sys.argv=[sys.argv[0]]
exec(open('scholar_T019_rep_check.py').read().split("N=int(")[0])
from fractions import Fraction as F
def profile(th, rho, N):
    s=word(th,rho%1,N); lp=lpf(s); best=[None]*(N+1); filled=0
    for t in range(1,N):
        while filled<lp[t]: filled+=1; best[filled]=t
    return best
th=cf_value([1,10],[2,1,1]); N=NARG
t0=time.time(); best=profile(th, F(13,20)-th, N)
print(f"N={N} time {time.time()-t0:.1f}s")
# local minima of r(n)/n by dyadic-ish blocks
for lo,hi in [(200,1000),(1000,5000),(5000,20000),(20000,40000),(40000,80000),(200,N//3)]:
    hi=min(hi,N//3); vals=[((n+best[n])/n,n) for n in range(lo,hi+1) if best[n]]
    if vals: m=min(vals); print(f"  n in [{lo},{hi}]: min r(n)/n = {m[0]:.5f} at n={m[1]}")
# convergent denominators
cf=[1,10]+[2,1,1]*8; q=[1,cf[0]]
for a in cf[1:]: q.append(a*q[-1]+q[-2])
print("q_k:", q[:16])
