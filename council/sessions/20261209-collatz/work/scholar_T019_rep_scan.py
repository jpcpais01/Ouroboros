# SCHOLAR T019: scan intercepts for slope [0;1,10,(2,1,1)] (Heretic T017's d=7 word) and report best min r(n)/n.
import sys, math
sys.argv=[sys.argv[0]]
exec(open('scholar_T019_rep_check.py').read().split("N=int(")[0])
from fractions import Fraction as F
th=cf_value([1,10],[2,1,1])
N=6000
res=[]
for rho in [F(13,20), F(13,20)-th, F(13,20)+th, 1-F(13,20)]+[F(k,97) for k in range(97)]:
    s=word(th,rho%1,N); m,_=rep_profile(s,150,N//3); res.append((m,float(rho%1)))
res.sort(reverse=True)
print("slope", float(th)); print("special intercepts first 4 entries computed; top 6 overall:")
for m,r in res[:6]: print(f"  rho={r:.5f}  min r(n)/n={m:.5f}")
print("value at rho=13/20 (BK convention):", [m for m,r in res if abs(r-0.65)<1e-12])
print("threshold kappa/(kappa-1) for d=7:", (lambda k:k/(k-1))(float(th)*math.log2(7)))
