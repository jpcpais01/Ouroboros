import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from craftsman_T009_common import *
d=load('polymarket')
d['age_sched']=(d.end_sched-d.t_start)/86400
print(d.y.mean(), len(d))
print('p_first dist: ==0.5',(d.p_first==0.5).mean(), 'p_first>0.5',(d.p_first>0.5).mean())
print(d.p_first.describe())
# gap by p_first bin
d['pf_bin']=pd.cut(d.p_first,[0,.02,.05,.1,.2,.35,.49,.51,.65,.8,.9,.95,1.0],include_lowest=True)
print(d.groupby('pf_bin').agg(n=('y','size'),y=('y','mean'),p=('p_first','mean')).assign(gap=lambda t:t.y-t.p))
# gap on p_a1 same bins
for c in ['p_a1','p_a3','p_a7','p_a30']:
    dd=d.dropna(subset=[c]); 
    b=pd.cut(dd[c],[0,.05,.2,.35,.49,.51,.65,.8,.95,1.0],include_lowest=True)
    print(c); print(dd.groupby(b).agg(n=('y','size'),y=('y','mean'),p=(c,'mean')).assign(gap=lambda t:t.y-t.p).round(3))
