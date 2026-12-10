# Phi(K,m) = X*(K,m) * C(K,m)/(K|D|) : heuristic size of min|x|/b for the most favourable denominator
# (b at the threshold where one cycle is expected). Compared with the observed max ratio (complete for ratio>=1, K<=1000).
import math
obs={(1,1):1,(2,1):1,(3,2):5,(8,5):1.888,(11,7):17,(19,12):9.11,(27,17):13.88,(65,41):8.389,(84,53):6.684,(149,94):1.507}
types=[(1,1),(2,1),(3,2),(5,3),(8,5),(11,7),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94),(233,147),(317,200),(401,253),(485,306),(1054,665),(1539,971),(24727,15601),(50508,31867)]
print("  (K,m)        delta        X*         K|D|/C(K,m)   Phi=X*C/(K|D|)   observed max ratio")
for K,m in types:
    d=K*math.log(2)-m*math.log(3)
    X=1/(3*math.expm1(d/m)) if d>0 else 1/(3*(-math.expm1(d/m)))
    D=abs(2**K-3**m)
    lC=math.lgamma(K+1)-math.lgamma(m+1)-math.lgamma(K-m+1)
    lD=math.log(D) if D.bit_length()<1000 else (D.bit_length()-60)*math.log(2)+math.log(D>>(D.bit_length()-60))
    lthr=math.log(K)+lD-lC
    print(f"  {str((K,m)):14s} {d:+.3e}  {X:10.4g}  10^{lthr/math.log(10):7.2f}  10^{(math.log(X)-lthr)/math.log(10):7.2f}     {obs.get((K,m),'none with ratio>=1 (census)' if K in (485,) else '-')}")
