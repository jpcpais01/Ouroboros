import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from craftsman_T009_common import *
d=load('polymarket')
d['age_sched']=(d.end_sched-d.t_start)/86400
print('life_sched vs computed', (d.age_sched-d.life_sched_days).abs().describe())
# stacked rows on clock s: price at lead N, age at signal = life_sched - N
rows=[]
for N in [1,2,3,7,14,30,60,90,180]:
    c=f'p_s{N}'; x=d.dropna(subset=[c])
    rows.append(pd.DataFrame(dict(id=x.id,event=x.event,y=x.y,p=x[c],lead=N,age=x.life_sched_days-N,p0=x.p_first,
       cat=x.neg_risk,end=x.end_sched,vol=x.volume)))
S=pd.concat(rows); S=S[S.age>=0.5]
print(len(S), S.age.describe())
S['z']=logit(S.p); S['z0']=logit(S.p0)
S['la']=np.log(S.age+1); S['ll']=np.log(S.lead)
cl=pd.factorize(S.event.astype(str))[0]
import statsmodels.api as sm
def fit(cols,label):
    X=sm.add_constant(S[cols]); 
    m=sm.GLM(S.y,X,family=sm.families.Binomial()).fit(cov_type='cluster',cov_kwds={'groups':cl})
    print(label); print(pd.DataFrame(dict(b=m.params,se=m.bse,z=m.params/m.bse)).round(3)); print('ll',round(m.llf,1))
    return m
S['z_la']=S.z*S.la; S['z_ll']=S.z*S.ll
fit(['z'],'base')
fit(['z','la'],'age intercept')
fit(['z','ll'],'lead intercept')
fit(['z','la','ll'],'age+lead intercept')
fit(['z','la','ll','z_la','z_ll'],'age+lead intercept and slope')
fit(['z','z0'],'z0')
fit(['z','z0','la'],'z0+age')
S['z0_la']=S.z0*S.la
fit(['z','z0','la','z0_la'],'z0 x age')
