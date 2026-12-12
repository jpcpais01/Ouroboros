"""skeptic_T012_gates: G2 (cost x2), G3 (end-day clusters, top-5 share), G4 (time halves), lag test for K6. DISCOVERY ONLY."""
import json, glob, importlib.util, numpy as np, pandas as pd
spec_=importlib.util.spec_from_file_location('pmh','/home/user/Ouroboros/tools/pm_holdout.py'); pmh=importlib.util.module_from_spec(spec_); spec_.loader.exec_module(pmh)
d=pd.read_csv('/home/user/pmdata/discovery/polymarket.csv.gz',low_memory=False)
d['eday']=(d.t_end//86400).astype(int)
specs={}
for f in sorted(glob.glob('/home/user/Ouroboros/council/sessions/20261212-prediction-markets/work/pm_specs/*.json')): specs[f.split('/')[-1].split('_')[0]]=json.load(open(f))
specs['K6']=dict(price_col='p_a3',query='p_a3>=0.35 and p_a3<0.95',side='no',half_spread=0.01,fee={'rate':0.04},hold_days=27)
def est(x,r):
    n=len(x); mu=r.mean(); S=x.assign(r=r).groupby('eday').r.agg(['sum','size']); G=len(S)
    se=np.sqrt(G/(G-1)*((S['sum']-mu*S['size'])**2).sum())/n
    top5=np.sort(np.abs(S['sum']-0))[-5:].sum()/np.abs(S['sum']).sum()
    return mu,se,G,top5
print(f"{'id':3s} {'n':>5s} {'net':>7s} {'se_day':>7s} {'t':>5s} {'x2cost':>7s} {'t_x2':>5s} {'half1':>7s} {'half2':>7s} {'top5share':>9s} {'brkeven_hs':>10s}")
for k,s in specs.items():
    dd=d[d[s['price_col']].notna()].copy(); T=pmh.trade_table(dd,s); selm=dd.index.isin(dd.query(s['query'],engine='python').index)&T['ok'].values
    x=dd[selm].copy(); r=(T['net']/T['cap'])[selm]; mu,se,G,top5=est(x,r)
    T2=pmh.trade_table(dd,s,mult=2.0); r2=(T2['net']/T2['cap'])[selm&T2['ok'].values]; x2=x[(T2['ok'].values)[selm]]; mu2,se2,_,_=est(x2,r2)
    med=x.t_end.median(); h1=r[x.t_end<med].mean(); h2=r[x.t_end>=med].mean()
    # break-even half spread (fee kept): find hs where mean return = 0
    lo,hi=0,0.2
    for _ in range(30):
        mid=(lo+hi)/2; s2=dict(s); s2['half_spread']=mid; T3=pmh.trade_table(dd,s2); ok=selm&T3['ok'].values; m=(T3['net']/T3['cap'])[ok].mean()
        if m>0: lo=mid
        else: hi=mid
    print(f"{k:3s} {len(x):5d} {mu:+.4f} {se:.4f} {mu/se:5.2f} {mu2:+.4f} {mu2/se2:5.2f} {h1:+.4f} {h2:+.4f} {top5:9.3f} {lo:10.4f}")
# K6 lag test: decide at age 1 (p_a1 in [.35,.95)), execute NO at the age-3 price p_a3 (2 days later); and decide at age 3, execute at age 7 price (4-day lag)
print('\nK6 lag tests (half-spread 1c, fee .04):')
for sig,exe,lo,hi in [('p_a1','p_a3',.35,.95),('p_a3','p_a7',.35,.95),('p_a1','p_a1',.35,.95),('p_a3','p_a3',.35,.95)]:
    dd=d[d[sig].notna()&d[exe].notna()&(d[sig]>=lo)&(d[sig]<hi)].copy()
    ask=(1-dd[exe])+0.01; fee=0.04*ask*(1-ask); cap=ask+fee; net=(1-dd.y)-cap; r=net/cap; mu,se,G,_=est(dd,r)
    print(f'  signal {sig} in [{lo},{hi}), execute at {exe}: n={len(dd)} net/$={mu:+.3f} se(end-day)={se:.3f}  mean p_sig={dd[sig].mean():.3f} mean p_exec={dd[exe].mean():.3f}')

# ---- martingale (mark-to-market) version of K6: Delta = (p_a7 if alive at age 7 else final outcome y) - p_a3 ; efficient null E[Delta]=0 (no resolution-lag, no outcomes needed for survivors)
print('\nK6 mark-to-market drift test (YES price falls from age 3 to age 7 / resolution):')
dd=d[(d.p_a3>=.35)&(d.p_a3<.95)].copy(); dd['exit']=np.where(dd.p_a7.notna(),dd.p_a7,dd.y.astype(float)); dd['delta']=dd['exit']-dd.p_a3
def cl(x,v):
    mu=v.mean(); S=x.assign(v=v).groupby('eday').v.agg(['sum','size']); G=len(S); n=len(x); se=np.sqrt(G/(G-1)*((S['sum']-mu*S['size'])**2).sum())/n; return mu,se
mu,se=cl(dd,dd.delta); print(f'  n={len(dd)}  mean delta={mu:+.4f}  se(end-day)={se:.4f}  t={mu/se:.2f}  sd(delta)={dd.delta.std():.3f}   [alive at 7: {dd.p_a7.notna().mean():.3f}]')
dd['outc']=dd.p_a3-dd.y.astype(float); mu2,se2=cl(dd,dd.outc); print(f'  outcome version (p_a3 - y): mean={mu2:+.4f} se={se2:.4f} t={mu2/se2:.2f} sd={dd.outc.std():.3f}')
s=dd[dd.p_a7.notna()]; mu3,se3=cl(s,s.delta); print(f'  survivors-only (alive at 7) delta: n={len(s)} mean={mu3:+.4f} se={se3:.4f} t={mu3/se3:.2f}')
