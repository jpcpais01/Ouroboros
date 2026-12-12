"""HERETIC idea round: how large is the calibration artifact when the 'lead time' is measured from the REALISED end?
Model: 'will X happen by T' markets, T=60 days. Each market has hazard h (lognormal across markets), PUBLICLY KNOWN, so the
price is exactly calibrated at every FIXED/ADAPTED time: p_t = 1-exp(-h (T-t)) while the event has not happened.
Event time tau~Exp(h); market closes at min(tau,T) (resolves YES early) or at T (NO).
Sample the price 'N days before the realised close' (the lead-time convention p_dN) and tabulate the empirical YES frequency by price bin.
Control: sample the price at fixed age t0 (adapted time, alive markets only)."""
import numpy as np
rng=np.random.default_rng(1)
M=2_000_000; T=60.0; N=7
h=np.exp(rng.normal(np.log(0.01),1.0,M))          # hazard per day, median 1%/day
tau=rng.exponential(1/h)
y=(tau<T).astype(int); end=np.minimum(tau,T)
ok=end>N                                           # need a price N days before close
t=end-N
p_lead=1-np.exp(-h*(T-t))                          # price at the anticipating time end-N (alive at t by construction)
# adapted control: price at fixed age 20 for markets still alive at 20
alive=tau>20; p_fix=1-np.exp(-h*(T-20))
bins=[0,.02,.05,.1,.2,.3,.5,.7,.9,1.0001]
def table(p,yy,name):
    print(name); print(" bin          n      mean_price  freq_YES   gap")
    for a,b in zip(bins[:-1],bins[1:]):
        m=(p>=a)&(p<b)
        if m.sum()>500: print(f" [{a:.2f},{b:.2f}) {m.sum():8d}  {p[m].mean():.4f}     {yy[m].mean():.4f}   {yy[m].mean()-p[m].mean():+.4f}")
table(p_lead[ok],y[ok],"ANTICIPATING sampling: price N=7d before realised close")
table(p_fix[alive],y[alive],"ADAPTED sampling: price at age 20d, markets alive at 20d")
