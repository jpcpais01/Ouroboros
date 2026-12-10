# Skeptic T031: direct check of Theorem U's bound B(j)=max_{r<=lam j}[P(K_r>=j)+sum_{K<j}C(r,K)2^-r rho^(j-K)]
import math, numpy as np
from scipy.special import gammaln, logsumexp
lam=math.log2(3); H=lambda p: -p*math.log2(p)-(1-p)*math.log2(1-p)
eta=1-H(1/lam)
def logB(j,rho):
    best=-1e300;br=0
    for r in range(0,int(math.floor(lam*j))+1):
        K=np.arange(0,r+1)
        lc=gammaln(r+1)-gammaln(K+1)-gammaln(r-K+1)-r*math.log(2)
        lt=np.where(K>=j,lc,lc+(j-K)*math.log(rho))
        s=logsumexp(lt)
        if s>best: best,br=s,r
    return best,br
for rho in [0.5,0.57735,0.58496,0.60,0.65]:
    for j in [50,200,800,3000]:
        b,r=logB(j,rho)
        print(f"rho={rho} j={j} B*3^(eta j)={math.exp(b+eta*j*math.log(3)):.4g}  B*j*3^(eta j)={j*math.exp(b+eta*j*math.log(3)):.4g} -log3(B)/j={-b/math.log(3)/j:.6f} argmax r-lam j={r-lam*j:.2f}",flush=True)
print("eta=",eta)
for rho in [0.3,0.5,0.58,0.58496,0.6,0.7]:
    best=-1e9
    for beta in np.linspace(1e-3,lam,4001):
        kap=np.linspace(1e-6,min(beta,1)-1e-12,2000); p=kap/beta
        f=beta*(-p*np.log2(p)-(1-p)*np.log2(1-p))-beta+(1-kap)*math.log2(rho)
        best=max(best,f.max())
        if beta>=1: best=max(best,beta*H(1/beta)-beta)
    print(f"rho={rho}: max f = {best:.6f} bits/j; corner -eta*lam={-eta*lam:.6f}; base-3 exponent {-best/lam:.6f}")
