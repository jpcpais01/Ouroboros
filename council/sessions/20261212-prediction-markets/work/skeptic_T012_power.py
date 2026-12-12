"""skeptic_T012_power: holdout power plan for 55 vs 240 end-days, with design effect from END-DAY clustering. DISCOVERY ONLY.
Model: se(G',m')^2 = (sigma^2/(G' m')) * (1 + (m'-1) rho),  rho from discovery deff = se_day^2/se_iid^2 = 1+(m-1) rho,  m = selected markets per end-day.
Also reports the two bounds: (A) pure common-shock scaling se~1/sqrt(G'), (B) pure idiosyncratic scaling se~1/sqrt(n')."""
import json, glob, importlib.util, numpy as np, pandas as pd, sys
spec_=importlib.util.spec_from_file_location('pmh','/home/user/Ouroboros/tools/pm_holdout.py'); pmh=importlib.util.module_from_spec(spec_); spec_.loader.exec_module(pmh)
d=pd.read_csv('/home/user/pmdata/discovery/polymarket.csv.gz',low_memory=False)
import os
CL=os.environ.get('CL','sched')
d['eday']=((d.end_sched if CL=='sched' else d.t_end)//86400).astype(int)
specs={}
for f in sorted(glob.glob('/home/user/Ouroboros/council/sessions/20261212-prediction-markets/work/pm_specs/*.json')):
    s=json.load(open(f)); specs[f.split('/')[-1].split('_')[0]]=s
specs['K6']=dict(price_col='p_a3',query='p_a3>=0.35 and p_a3<0.95',side='no',half_spread=0.01,fee={'rate':0.04},hold_days=27)
Z_A=2.39; Z_B=0.84   # one-sided alpha 0.05/6, power 0.8
rows=[]
recent=(d.end_sched>=pd.Timestamp('2025-10-01').timestamp())
for k,s in specs.items():
    dd=d[d[s['price_col']].notna()].copy(); T=pmh.trade_table(dd,s); 
    selm=dd.index.isin(dd.query(s['query'],engine='python').index)&T['ok'].values
    x=dd[selm].copy(); r=(T['net']/T['cap'])[selm].values; x['r']=r
    n=len(x); m_bar=n/x.eday.nunique(); G=x.eday.nunique(); mu=r.mean(); sd=r.std(ddof=1)
    S=x.groupby('eday').r.sum(); se_day=np.sqrt(G/(G-1)*((S-mu*x.groupby('eday').size())**2).sum())/n; se_iid=sd/np.sqrt(n)
    deff=(se_day/se_iid)**2; rho=max((deff-1)/(m_bar-1),0) if m_bar>1 else 0
    mr=x[x.end_sched>=pd.Timestamp('2025-10-01').timestamp()]; m_recent=len(mr)/max(mr.eday.nunique(),1)
    out=dict(id=k,n=n,G=G,m_bar=round(m_bar,1),m_recent=round(m_recent,1),mean=round(mu,4),sd=round(sd,3),se_iid=round(se_iid,4),se_day=round(se_day,4),deff=round(deff,2),rho=round(rho,3),t_day=round(mu/se_day,2))
    rho=min(rho,1.0)
    for tag,Gp,fac in [('old',55,6.8/20.4),('new',240,4*6.8/20.4)]:
        npr=n*fac; mp=npr/Gp
        se=np.sqrt(sd**2/npr*(1+(mp-1)*rho)); out[f'n_{tag}']=int(npr); out[f'se_{tag}']=round(se,4); out[f'MDE_{tag}']=round((Z_A+Z_B)*se,4)
        out[f'pow_est_{tag}']=round(float(__import__('scipy.stats',fromlist=['norm']).norm.sf(Z_A-mu/se)),3) if mu>0 else 0.0
    rows.append(out)
df=pd.DataFrame(rows); pd.set_option('display.width',250); pd.set_option('display.max_columns',40); print(df.to_string(index=False))
df.to_csv('/home/user/Ouroboros/council/sessions/20261212-prediction-markets/work/skeptic_T012_power.csv',index=False)
