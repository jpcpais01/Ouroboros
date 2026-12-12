# HERETIC T022 (stand-behind): within the F1 band, does outcome depend on lifetime volume given the age-3 price?
# Discovery only. Descriptive: volume is look-ahead. Tests whether the frame (volume>=20k) can by itself create the F1 gap.
import pandas as pd, numpy as np
import statsmodels.api as sm
d = pd.read_csv('/home/user/pmdata/discovery/polymarket.csv.gz')
b = d[(d.p_a3>=.35)&(d.p_a3<.95)].copy()
b['no_price']=1-b.p_a3
b['gain']=(1-b.y)-b.no_price           # per-contract gross gain of NO at mid
b['lv']=np.log(b.volume)
print('n',len(b),'gross per contract',b.gain.mean().round(4),'per $',(b.gain.sum()/b.no_price.sum()).round(4))
print('volume quantiles', b.volume.quantile([0,.1,.25,.5,.75,.9,.99]).round(0).tolist())
b['vb']=pd.qcut(b.volume,6)
g=b.groupby('vb',observed=True).apply(lambda x: pd.Series(dict(n=len(x),gain_c=100*x.gain.mean(),per_d=100*x.gain.sum()/x.no_price.sum(),se=100*x.gain.std()/np.sqrt(len(x)))))
print(g.round(2))
# logit y ~ logit p + log volume (event-cluster)
X=sm.add_constant(np.column_stack([np.log(b.p_a3/(1-b.p_a3)), b.lv-b.lv.mean()]))
m=sm.Logit(b.y,X).fit(disp=0,cov_type='cluster',cov_kwds={'groups':b.event.factorize()[0]})
print(m.summary().tables[1])
# gap with volume>=Q: what would the gap be at the lowest-volume edge? linear extrapolation of gain on log volume
r=sm.OLS(b.gain,sm.add_constant(b.lv)).fit(cov_type='cluster',cov_kwds={'groups':b.event.factorize()[0]})
print('gain_c on log volume: intercept',r.params.iloc[0].round(4),'slope',r.params.iloc[1].round(4),'se',r.bse.iloc[1].round(4))
for v in [5e3,1e4,2e4,5e4,1e5,3e5]:
    print('extrap gain at volume',v, round(100*(r.params.iloc[0]+r.params.iloc[1]*np.log(v)),2),'c')
s=b[b.neg_risk==False]
r2=sm.OLS(s.gain,sm.add_constant(np.log(s.volume))).fit(cov_type='cluster',cov_kwds={'groups':s.event.factorize()[0]})
print('standalone: slope',r2.params.iloc[1].round(4),'se',r2.bse.iloc[1].round(4),'extrap at 5k,10k,20k,100k',[round(100*(r2.params.iloc[0]+r2.params.iloc[1]*np.log(v)),2) for v in [5e3,1e4,2e4,1e5]])
