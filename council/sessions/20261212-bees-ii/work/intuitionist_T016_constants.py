"""rho(r), q(r), kappa(r), c2(r) for the haplodiploid two-type Poisson process; and numerical check of the
pointwise domination Bin(n,p)(k) <= exp(p k + lam - n p) Poi(lam)(k) for lam >= n p  (used in the coupling step)."""
import numpy as np, math
from scipy.stats import binom, poisson
phi=(1+5**.5)/2
def consts(r):
    q=np.zeros(2)
    for _ in range(20000):
        q=np.array([math.exp(q[0]-1+r*(q[1]-1)), math.exp((q[0]-1)/r)])
    L=np.array([[1,r],[1/r,0]])
    J=np.diag(q)@L
    rho=max(abs(np.linalg.eigvals(J)))
    kappa=math.log(1/rho)/math.log(phi)
    c2=1/math.log(phi)+1/math.log(1/rho)
    return q,rho,kappa,c2
for r in (0.1,0.25,0.5,1,2,4,10):
    q,rho,k,c2=consts(r)
    print("r=%-5g q=(%.5f,%.5f) rho=%.6f kappa=%.5f c2=%.4f  [1/ln phi=%.4f, 1/ln(1/rho)=%.4f]"%(r,q[0],q[1],rho,k,c2,1/math.log(phi),1/math.log(1/rho)))
# convexity argument: J(q)(1-q) <= (1-q), strict somewhere
r=1; q,rho,k,c2=consts(r); L=np.array([[1,r],[1/r,0]]); J=np.diag(q)@L
print("J(1-q) =",J@(1-q)," (1-q) =",1-q)
# domination check
worst=0
rng=np.random.default_rng(1)
for _ in range(200000):
    n=int(rng.integers(1,2000)); p=float(rng.uniform(0,min(1,50/n))); k=int(rng.integers(0,min(n,60)+1))
    lam=n*p*(1+float(rng.uniform(0,0.5)))+1e-12
    lhs=binom.logpmf(k,n,p); rhs=p*k+lam-n*p+poisson.logpmf(k,lam)
    worst=max(worst,lhs-rhs)
print("max over 2e5 random (n,p,k,lam) of log Bin - log bound  (must be <=0):",worst)
