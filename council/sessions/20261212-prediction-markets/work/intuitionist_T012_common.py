import sys; sys.path.insert(0,'/home/user/Ouroboros/council/sessions/20261212-prediction-markets/work')
import numpy as np, pandas as pd, statsmodels.api as sm, warnings; warnings.filterwarnings('ignore')
from craftsman_T009_common import load, logit, expit
LEADS=[1,2,3,7,14,30,60,90,180]
def stack(d):
    rows=[]
    for N in LEADS:
        c=f'p_s{N}'; x=d.dropna(subset=[c])
        rows.append(pd.DataFrame(dict(id=x.id,event=x.event.astype(str),y=x.y,p=x[c],lead=N,age=x.life_sched_days-N,p0=x.p_first,
          negrisk=x.neg_risk.astype(float),end=x.end_sched,q=x.question)))
    S=pd.concat(rows,ignore_index=True); S=S[S.age>=0.5].copy()
    S['z']=logit(S.p); S['z0']=logit(S.p0); S['la']=np.log(S.age+1); S['ll']=np.log(S.lead)
    S['wk']=(S.end//604800).astype(int)
    return S
def glm(S,cols,groups='event',offset=None):
    X=sm.add_constant(S[cols]) if cols else np.ones((len(S),1))
    g=pd.factorize(S[groups])[0]
    return sm.GLM(S.y,X,family=sm.families.Binomial(),offset=offset).fit(cov_type='cluster',cov_kwds={'groups':g})
def tab(m): return pd.DataFrame(dict(b=m.params,se=m.bse,z=m.params/m.bse)).round(3)
