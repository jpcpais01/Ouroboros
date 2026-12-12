"""Dance angular scatter vs distance from Zenodo 13736476 (Palmer), 10892587, 7928121 + Tanner&Visscher 2010.
Writes work/data/craftsman_T012_data.json"""
import pandas as pd, numpy as np, json, io
rng=np.random.default_rng(1)
x=pd.read_excel('/tmp/bz/z1/as.xlsx',sheet_name=None)
a=x['2017'][['site','duration.seconds','dur.SD','angle.sd']].copy(); a.columns=['site','T','Tsd','asd']; a['yr']=2017
b=x['2016'].copy()
b=b[['site','duration.seconds','dur.sd','angle.sd']]; b.columns=['site','T','Tsd','asd']; b['yr']=2016
D=pd.concat([a,b]).dropna(); D=D[(D['T']>0)&(D.asd>0)]
print(len(D),'dances; sites',D.site.nunique())
# calibration: Sussex-type, ~ 1 s of waggle ~ 1 km is crude; slope vs T used directly
edges=np.array([0.2,0.4,0.6,0.8,1.0,1.3,1.7,2.2,3.0,4.5,12.5])
res=[]
sites=D.site.unique()
for lo,hi in zip(edges[:-1],edges[1:]):
    s=D[(D['T']>=lo)&(D['T']<hi)]
    med=s.asd.median(); rms=np.sqrt((s.asd**2).mean()); cv=(s.Tsd/s['T']).median()
    # cluster bootstrap over sites
    bs=[]
    for _ in range(400):
        ss=rng.choice(sites,len(sites)); t=pd.concat([s[s.site==q] for q in ss]); bs.append(t.asd.median())
    res.append(dict(lo=lo,hi=hi,n=len(s),Tmed=float(s['T'].median()),med=med,rms=rms,lo95=np.percentile(bs,2.5),hi95=np.percentile(bs,97.5),cvT=cv))
    print(res[-1])
# log-log slope of per-dance asd on T (OLS, site-cluster bootstrap), T in 0.4..6
S=D[(D['T']>0.4)&(D['T']<6)]
def slope(t): return np.polyfit(np.log(t['T']),np.log(t.asd),1)[0]
sl=slope(S); bs=[slope(pd.concat([S[S.site==q] for q in rng.choice(sites,len(sites))])) for _ in range(300)]
print('slope',sl,np.percentile(bs,[2.5,97.5]))
# robust slope of binned medians
Tm=np.array([r['Tmed'] for r in res]); M=np.array([r['med'] for r in res])
print('binned slope',np.polyfit(np.log(Tm[2:]),np.log(M[2:]),1))
# 10892587
y=pd.read_excel('/tmp/bz/z2/res.xlsx',sheet_name='Exp 1-2 & Control analysis 2')
c=[k for k in y.columns if 'Distance' in k][0]; sd=[k for k in y.columns if 'angle standard' in k][0]
g=y.groupby(c)[sd].agg(['count','median','mean','std']); print(g)
z2=[dict(d=float(k),n=int(r['count']),med=float(r['median']),mean=float(r['mean']),sd=float(r['std'])) for k,r in g.iterrows()]
# Berlin 2019: within-dance circular sd of waggle_angle per feeder
dn=pd.read_csv('/tmp/bz/z3/Berlin2019_dances.csv',parse_dates=['ts_from','ts_to'])
ph=pd.read_csv('/tmp/bz/z3/ph19.csv',parse_dates=['timestamp'])
print(ph.waggle_angle.describe())
out=[]
for cam,grp in dn.groupby('cam_id'):
    pp=ph[ph.cam_id==cam].sort_values('timestamp'); ts=pp.timestamp.values.astype('datetime64[ns]').astype(np.int64)
    ang=pp.waggle_angle.values
    for _,r in grp.iterrows():
        i0=np.searchsorted(ts,np.datetime64(r.ts_from.tz_convert(None),'ns').astype(np.int64)); i1=np.searchsorted(ts,np.datetime64(r.ts_to.tz_convert(None),'ns').astype(np.int64))
        if i1-i0>=5:
            th=ang[i0:i1]; R=np.hypot(np.cos(th).mean(),np.sin(th).mean())
            out.append((r.feeder_cam_id,i1-i0,np.degrees(np.sqrt(-2*np.log(R)))))
B=pd.DataFrame(out,columns=['feeder','n','csd']); print(B.groupby('feeder').csd.agg(['count','median','mean']))
z3=[dict(feeder=float(k),n=int(r['count']),med=float(r['median'])) for k,r in B.groupby('feeder').csd.agg(['count','median']).iterrows()]
# Tanner & Visscher 2010 (opened by Scholar): mean abs deviation 15.6 deg @200 m, 6.2 @1000 m (only endpoints quoted in T010)
json.dump(dict(bins=res,slope=sl,slope_ci=list(np.percentile(bs,[2.5,97.5])),z2=z2,z3=z3,n=len(D)),open('data/craftsman_T012_data.json','w'),default=float,indent=1)
