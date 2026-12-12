# compare exact -ln P(W>x) (pmf iteration, Aitken-extrapolated in k) with
#  (a) Legendre/Chernoff exponent  Lam*(x)=sup_s (s x - ln E e^{sW})  from the exact tower functional equation
#  (b) cheapest ONE-generation burst: min -ln[Pois(nF;1)Pois(nM;1)] s.t. nF + nM/phi >= phi x (grandchildren typical)
import numpy as np, mpmath as mp
from scipy.stats import poisson
from scipy.special import gammaln
phi=(1+5**.5)/2
R=np.load('craftsman_T010_wtail_K2500.npy'); xs=[2,3,5,8,10,12,15,20,25,30,40,50,60]; K=2500
def pinf(j,x):
    ks=[k for k in range(1,11) if x*phi**k < 0.8*1.39*K][-3:]
    p=[R[k-1][j] for k in ks]; d1=p[1]-p[0]; d2=p[2]-p[1]
    return p[2]+d2*(d2/d1)/(1-d2/d1)
# tower MGF: a_F(s)=ln E_F e^{sW}, a_M similarly; psi(s)=f(psi(s/phi)); r=1
def a_of(s):
    s0=float(s); k=0
    while s0>1e-9: s0/=phi; k+=1
    aF=s0*1.0; aM=s0/phi        # first order (second order error ~1e-9 relative)
    for _ in range(k):
        eF=np.expm1(aF); eM=np.expm1(aM)
        aF,aM=eF+eM,eF
        if aF>700: return np.inf
    return aF
def cost(x):
    best=0;
    for ls in np.linspace(-3,3,6001):
        s=np.exp(ls); a=a_of(s)
        if np.isfinite(a): best=max(best,s*x-a)
    return best
def burst(x):
    best=1e9
    for nF in range(0,400):
        need=phi*x-nF
        nM=max(0,int(np.ceil(need*phi))) if need>0 else 0
        lp=-(poisson.logpmf(nF,1)+poisson.logpmf(nM,1))
        best=min(best,lp)
    return best
print(" x   exact -lnP   Chernoff Lam*   diff    1-gen burst   burst/exact")
for j,x in enumerate(xs):
    if x>20: break
    P=pinf(j,x); ex=-np.log(P); ch=cost(x); bu=burst(x)
    print(f"{x:3d}  {ex:9.3f}   {ch:9.3f}   {ex-ch:6.3f}   {bu:9.3f}   {bu/ex:6.2f}")
# Chernoff beyond reach
print("Chernoff L(x)=Lam*/x:",[(x,round(cost(x)/x,3)) for x in [5,10,20,40,80,160,1000]])
