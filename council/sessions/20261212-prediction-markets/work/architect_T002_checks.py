# Architect idea-round sanity checks (no market data used): (1) logit-normal belief dispersion => logit-slope b=sqrt(1+pi s^2/8);
# (2) Kelly growth = KL; (3) winner's curse for NESTED threshold family ~ sqrt(2 ln ln n) vs sqrt(2 ln K) for K independent rules.
import numpy as np
from scipy.special import expit, logit
rng=np.random.default_rng(0)
# (1)
print("(1) price = E sigma(logit f + s*eps) vs probit approx")
for s in (0.5,1.0,1.5):
    z=rng.standard_normal(400000)
    for f in (0.02,0.05,0.2,0.5,0.9):
        p=expit(logit(f)+s*z).mean(); b=np.sqrt(1+np.pi*s*s/8)
        print(f" s={s} f={f}: p_exact={p:.4f} p_approx={expit(logit(f)/b):.4f}   delta=f-p={f-p:+.4f}")
# (2)
f,c=0.07,0.05; q=np.linspace(0,.99,100000); g=f*np.log(1+q*(1-c)/c)+(1-f)*np.log(1-q)
KL=f*np.log(f/c)+(1-f)*np.log((1-f)/(1-c)); print("(2) max growth",g.max(),"KL",KL,"argmax",q[g.argmax()],"(f-c)/(1-c)",(f-c)/(1-c))
# (3)
n=20000; reps=2000
S=np.cumsum(rng.standard_normal((reps,n)),axis=1)
m=np.arange(1,n+1); T=S/np.sqrt(m)
m0=100
print("(3) E sup_{m0<=m<=n} S_m/sqrt(m) =",T[:,m0-1:].max(1).mean(), " sqrt(2 ln ln n)=",np.sqrt(2*np.log(np.log(n))),
      " sqrt(2 ln K) with K=n/m0 indep:",np.sqrt(2*np.log(n/m0)), " E max of K=%d iid N(0,1)="%(n//m0), rng.standard_normal((reps,n//m0)).max(1).mean())
