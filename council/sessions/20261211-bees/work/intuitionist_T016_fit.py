"""INTUITIONIST T016: sharp-vs-smooth knee on Palmer (Zenodo 13736476) binned data; per-site (A, sigma0) test.
Model: lateral sd s(T)=(A^q+(sig0*T)^q)^(1/q); q=2 hyperbola (Craftsman), q->inf sharp max. T proxy d=T*1km/s."""
import json, numpy as np, pandas as pd
from scipy.optimize import least_squares
d=json.load(open('data/craftsman_T012_data.json'))['bins']
T=np.array([b['Tmed'] for b in d]); M=np.array([b['med'] for b in d])
se=np.array([(b['hi95']-b['lo95'])/3.92 for b in d])
def model(p,T,q): A,s0=p; return (A**q/T**q+s0**q)**(1/q)   # angular sd in deg (=lateral/T)
out={}
for q in [1,2,3,4,6,10,30]:
    f=lambda p: (model(p,T,q)-M)/se
    best=min((least_squares(f,[a,s]) for a in [3,6,10] for s in [4,8,12]),key=lambda r:r.cost)
    A,s0=best.x; chi=2*best.cost; out[q]=(A,s0,chi); print('q',q,'A %.2f deg*s sig0 %.2f deg chi2 %.1f (8 dof)'%(A,s0,chi))
# constant-angle and pure 1/T for reference
print('const chi2',(((M-np.average(M,weights=1/se**2))/se)**2).sum())
# per-site fits (q=2) using raw per-dance angle.sd (median-robust: fit to site-wise binned medians in 3 T-bins is too thin; use per-dance Huber)
x=pd.read_excel('/tmp/bz/z1/as.xlsx',sheet_name=None)
a=x['2017'][['site','duration.seconds','angle.sd']].copy(); b=x['2016'][['site','duration.seconds','angle.sd']].copy()
a.columns=b.columns=['site','T','asd']; D=pd.concat([a,b]).dropna(); D=D[(D['T']>0.2)&(D.asd>0)]
rows=[]
for s,g in D.groupby('site'):
    if len(g)<80: continue
    f=lambda p: np.log(np.sqrt((p[0]/g['T'])**2+p[1]**2))-np.log(g.asd)
    r=least_squares(f,[5,8],loss='soft_l1',f_scale=0.5,bounds=([0.01,0.5],[60,60]))
    rows.append((s,len(g),abs(r.x[0]),abs(r.x[1]))); 
R=pd.DataFrame(rows,columns=['site','n','A','sig0']); print(R.round(2).to_string())
print('CV A %.2f  CV sig0 %.2f ; corr(A,sig0)=%.2f ; corr(knee A/sig0, A)=%.2f'%(R.A.std()/R.A.mean(),R.sig0.std()/R.sig0.mean(),R.A.corr(R.sig0),(R.A/R.sig0).corr(R.A)))
json.dump(dict(q={str(k):v for k,v in out.items()},sites=R.to_dict('list')),open('data/intuitionist_T016_fit.json','w'),default=float)
