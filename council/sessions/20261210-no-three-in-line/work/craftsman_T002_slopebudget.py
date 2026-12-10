# CRAFTSMAN T002: how the Poisson penalty E(n) = (2/n)^3 N3(n) is spread over slope heights.
# E_Q(n): only collinear triples whose primitive direction (p,q) has max(|p|,|q|) <= Q.
# Prediction: E_Q ~ (24/pi^2) n ln Q + O(n)  ("every dyadic scale of slopes costs the same").
import numpy as np
from math import log, pi
for n in [500,2000]:
    a=np.arange(1,n,dtype=np.int64); G=np.gcd.outer(a,a); H=np.maximum.outer(a,a)//G  # height of direction
    W=np.outer(n-a,n-a).astype(float)*(G-1)
    tot=2*W.sum()*(2/n)**3
    for Q in [1,2,4,8,16,32,64,128,256,512,1024]:
        if Q>=n: break
        EQ=2*W[H<=Q].sum()*(2/n)**3
        print(n,Q,"E_Q=%.1f  E_Q/n=%.3f  (24/pi^2)lnQ=%.3f  diff=%.3f"%(EQ,EQ/n,24/pi**2*log(Q),EQ/n-24/pi**2*log(Q)))
    print(n,"total E/n=%.3f; entropy 2 ln n - 2 + 4.70... ; need E_Q/n > lnM/n - (other)"%(tot/n))
