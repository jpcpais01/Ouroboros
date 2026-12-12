# Skeptic T010 audit: (a) tau constants of Theorem L, (b) functional equation for a_F = ln E e^{sW} vs simulation (r=1,2,0.5)
import numpy as np, math, mpmath as mp
phi=(1+5**.5)/2
# (a) tau recursion
t=1.0; out=[]
for k in range(1,60):
    t=math.log(1+t/phi); out.append(phi**k*t)
print("phi^k tau_k: k=1..6",[round(x,5) for x in out[:6]],"limit",out[-1],"claimed lower bound 1-phi/2 =",1-phi/2,"min over k:",min(out))
# also exact: prod(1-phi^-j/2) check
# (b) simulate two-type Poisson process, W_k = Z_k/phi^k, Z=F+ M/(r phi); compare E e^{sW} with tower recursion
def a_of(s,r):
    s0=s; k=0
    while s0>1e-9: s0/=phi; k+=1
    # second order: a_F(s0) ~ s0 + sigma2/2 s0^2; ignore (1e-9 rel)
    aF=s0*1.0; aM=s0/(r*phi)
    for _ in range(k):
        eF=math.expm1(aF); eM=math.expm1(aM)
        aF,aM=eF+r*eM, eF/r
    return aF
rng=np.random.default_rng(1)
for r in (1.0,2.0,0.5):
    n=200000; K=14
    F=np.ones(n); M=np.zeros(n)
    F=np.ones(n,dtype=np.int64); M=np.zeros(n,dtype=np.int64)
    for k in range(K):
        F,M=rng.poisson(F+M/r), rng.poisson(r*F)
    W=(F+M/(r*phi))/phi**K
    print("r=",r,"E W=",W.mean())
    for s in (0.5,1.0,2.0):
        print("  s=",s,"sim E e^{sW}=",np.exp(s*W).mean()," tower exp(a_F(s))=",math.exp(a_of(s,r)))
