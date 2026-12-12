"""CRAFTSMAN idea round: exact break-even / sample-size tables and a synthetic demo of the life_days look-ahead artifact.
No real data used (none present yet). Run: python3 council/sessions/20261212-prediction-markets/work/craftsman_T002_theory_synth.py"""
import numpy as np
from math import sqrt, log
from scipy.stats import norm
rng = np.random.default_rng(0)

print("== 1. buy NO at YES-price p: expected net per $ staked = (p - f - s - fee)/(1-p+s); breakeven f*; needed n_eff for 80% power, 5% two-sided")
print("p     s     fee      f*(breakeven)  rel.miscal  sd(win)  n_eff(for edge=1/2 of p-f*... )")
for p in (0.01,0.02,0.05,0.10,0.20,0.50,0.80,0.95):
    for s in (0.005,0.01):
        q = 1-p+s; fee = 0.07*q*(1-q)             # Kalshi-style, per contract, on side bought
        fstar = p - s - fee                       # E[net per contract] = (1-f) - q - fee = p - f - s - fee
        # detect an edge of size delta=0.01 absolute per contract at f near p: sd of per-contract payoff sqrt(f(1-f))
        sd = sqrt(max(fstar,1e-6)*(1-fstar)) if fstar>0 else float('nan')
        delta = 0.01
        n = ((norm.ppf(.975)+norm.ppf(.8))*sd/delta)**2 if fstar>0 else float('nan')
        print(f"{p:.2f} {s:.3f} {fee:.4f}  {fstar:.4f}        {1-fstar/p if fstar>0 else float('nan'):6.2f}    {sd:.3f}   {n:9.0f}")

print("\n== 2. log-score gain vs profit: D(f||p) (nats/market) vs first-order profit (p-f), longshots")
for p,f in ((0.05,0.04),(0.05,0.03),(0.10,0.08),(0.02,0.01),(0.5,0.48)):
    D = f*log(f/p)+(1-f)*log((1-f)/(1-p)); print(f"p={p} f={f}: D(f||p)={D:.5f}  approx (f-p)^2/(2p(1-p))={(f-p)**2/(2*p*(1-p)):.5f}  profit/contract(NO, no cost)={p-f:.3f}")

print("\n== 3. look-ahead artifact: 'by date' markets, event arrives Poisson(rate lam) on horizon H=60d; market quotes the fair price 1-exp(-lam*remaining) (PERFECTLY calibrated)")
n=400000; H=60.0
lam = rng.gamma(2.0, 0.01, n)                    # heterogeneous hazard per day
T = rng.exponential(1/lam)                       # event time
y = (T<=H).astype(int)
end = np.where(y==1, T, H)                       # ex-post 'last observation' = event time if early else H
for lead in (7,):
    traded = end>lead                            # market exists at lead days before ex-post end
    p_fair = 1-np.exp(-lam*(end-0)) # not used
    t_now = end-lead                             # trading time lead days before ex-post end
    rem = H - t_now
    p = 1-np.exp(-lam*rem)                       # fair price of 'event occurs before H' given not yet occurred
    for lo,hi in ((0.0,0.05),(0.05,0.10),(0.10,0.3),(0.3,1)):
        m = traded&(p>=lo)&(p<hi)
        # honest (no look-ahead): condition on 'event has not happened yet at time t_now' only, with rem fixed schedule
        t0 = H-lead - 0.0 if False else None
        print(f"ex-post lead={lead}d  p in [{lo},{hi}): n={m.sum():7d} mean p={p[m].mean():.4f} freq y={y[m].mean():.4f}  NO-edge per contract={p[m].mean()-y[m].mean():+.4f}")
    # honest version: fix calendar time t=H-7 for everyone alive at that time
    alive = T>H-lead; p2=1-np.exp(-lam*lead)
    for lo,hi in ((0.0,0.05),(0.05,0.10),(0.10,0.3),(0.3,1)):
        m = alive&(p2>=lo)&(p2<hi); 
        # y given alive at H-7: event within next 7 days
        print(f"calendar t=H-7 alive   p in [{lo},{hi}): n={m.sum():7d} mean p={p2[m].mean():.4f} freq y={y[m].mean():.4f}  NO-edge={p2[m].mean()-y[m].mean():+.4f}")
print("(perfect calibration is destroyed by conditioning on the ex-post end: fake NO edge of the order of the whole price)")

print("\n== 4. winner's curse: K rules each with true edge 0, estimated from n_eff markets of sd 0.2; E[max t] and E[max edge est]")
for K in (10,100,1000,10000):
    for n_eff in (500,5000):
        est = rng.normal(0,0.2/sqrt(n_eff),(2000,K)).max(1).mean()
        print(f"K={K:6d} n_eff={n_eff:5d}: E[max estimate]={est:.4f}  bound sigma*sqrt(2lnK)={0.2/sqrt(n_eff)*sqrt(2*log(K)):.4f}")

print("\n== 5. neg-risk identity: sum_i(y_i - p_i) = 1 - sum_i p_i ; hedged 'buy NO on all' profit = sum p - 1 deterministic; fee break-even")
for m in (3,5,10,50,100):
    for over in (0.01,0.03,0.10):
        p = np.full(m,(1+over)/m); q=1-p; fee=0.07*q*(1-q)
        print(f"m={m:3d} overround={over:.2f}: gross profit={over:.3f}  cost={ (1-p).sum():.3f} fees={fee.sum():.4f} net={over-fee.sum():+.4f}")
