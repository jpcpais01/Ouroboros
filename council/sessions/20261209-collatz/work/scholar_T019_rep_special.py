# SCHOLAR T019: the four natural readings of 'intercept 13/20' for slope [0;1,10,(2,1,1)], plus complement word.
import sys, math
sys.argv=[sys.argv[0]]
exec(open('scholar_T019_rep_check.py').read().split("N=int(")[0])
from fractions import Fraction as F
th=cf_value([1,10],[2,1,1]); N=12000
for lab,rho in [("BK rho=13/20",F(13,20)),("0-indexed (rho-th)",F(13,20)-th),("rho+th",F(13,20)+th),("1-13/20",F(7,20)),("grid best 71/97",F(71,97))]:
    s=word(th,rho%1,N); m,_=rep_profile(s,200,N//3)
    print(f"{lab:22s} rho={float(rho%1):.5f} min_(200..4000) r(n)/n={m:.5f}")
