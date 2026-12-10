# Galton-Watson test of FE (Visionary T008 §3): if the cascade e_Y = F_* e_2Y had independent fibres, Y e_Y would
# have the law of W = (1/2) sum_{i<=xi} W_i, xi = empirical fibre-size law of F (Y=2^22). Population dynamics.
import numpy as np
rng=np.random.default_rng(1)
p=np.array([0.0,5.52e-01,2.35e-01,9.33e-02,4.17e-02,2.72e-02,1.80e-02,1.14e-02,7.26e-03,4.72e-03,3.02e-03,1.98e-03,1.28e-03,8.74e-04,5.78e-04,3.69e-04,2.43e-04,1.67e-04,1.13e-04,7.27e-05,5.22e-05,2.74e-05,1.88e-05,1.67e-05,1.05e-05,5.72e-06,4.53e-06,1.91e-06,1.67e-06,1.43e-06,4.77e-07,7.15e-07,7.15e-07,0,0,0,2.38e-07])
p/=p.sum(); print("offspring mean",(np.arange(len(p))*p).sum())
P=2_000_000; W=np.ones(P)
for it in range(40):
    xi=rng.choice(len(p),size=P,p=p); tot=xi.sum()
    draws=W[rng.integers(0,P,size=tot)]
    W=0.5*np.add.reduceat(draws,np.concatenate([[0],np.cumsum(xi)[:-1]]))
    W/=W.mean()
ts=np.arange(2,22,2)
print("GW model  P(W>t):", " ".join(f"{(W>t).mean():.2e}" for t in ts))
print("data Y=2^22      :  1.59e-01 4.36e-02 1.36e-02 4.57e-03 1.59e-03 5.42e-04 1.95e-04 7.08e-05 2.48e-05 8.34e-06")
print("var W (model)=",W.var())
