# Soft counter-model to "S1 + T-invariance up to o(1) => 0-1 law":
# S_q = {n : frac(q*log2 n) < 1/2}, q a convergent denominator of log2 3.
# Exactly x2-invariant; shift error O(q/n); T-invariance error ~ ||q log2 3|| (odd branch rotates phase).
import numpy as np, mpmath as mp
mp.mp.dps=30
a=mp.log(3,2)
for q in [1,2,5,12,41,53,306,665,15601]:
    dist=abs(q*a-mp.nint(q*a))
    for X in [2**24]:
        n=np.arange(X//2,X,dtype=np.float64)
        ph=lambda v: np.mod(q*np.log2(v),1.0)<0.5
        s=ph(n); Tn=np.where(n%2==1,(3*n+1)/2,n/2); sT=ph(Tn)
        s1=ph(n+1)
        print(f"q={q:6d} ||q log2 3||={float(dist):.2e}  dens(S on [X/2,X))={s.mean():.4f}  P(1_S(n)!=1_S(Tn))={np.mean(s!=sT):.2e}  P(1_S(n)!=1_S(n+1))={np.mean(s!=s1):.2e}")
