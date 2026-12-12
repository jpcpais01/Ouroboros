from intuitionist_T012_common import *
d=load('polymarket'); S=stack(d)
S['la_z']=S.z*S.la; S['ll_z']=S.z*S.ll
S['t_start']=pd.Series(d.set_index('id').t_start.reindex(S.id).values,index=S.index)
# --- era control: do era dummies vanish once age is controlled?
S['ts']=pd.to_datetime(S.t_start,unit='s'); 
e1,e2=pd.Timestamp('2025-06-21'),pd.Timestamp('2025-11-19')
S['E']=np.select([S.ts<e1,S.ts<e2],[1,2],3)
print(S.groupby('E').agg(n=('y','size'),age_med=('age','median'),la=('la','mean'),lead_med=('lead','median')))
for E in (1,2,3):
    S[f'E{E}z']=(S.E==E)*S.z; S[f'E{E}']=(S.E==E).astype(float)
print('--- slope by era, no age control (cluster event)')
for E in (1,2,3):
    g=S[S.E==E]; m=glm(g,['z']); print(E,len(g),m.params.round(3).tolist(),m.bse.round(3).tolist())
print('--- slope by era WITH age control: logit f = a + a_ll*ll + (b0 + b1*la) z, era dummy shifts on slope')
m=glm(S,['ll','z','la_z','E2z','E3z','E2','E3']); print(tab(m))
m0=glm(S,['ll','z','E2z','E3z','E2','E3']); print('without age term'); print(tab(m0))
# longshot band gap by era, with/without age model
# --- out-of-time prediction: split on end_sched median
med=S.end.median(); D1=S[S.end<med].copy(); D2=S[S.end>=med].copy(); print('D1',len(D1),'D2',len(D2), pd.to_datetime(med,unit='s'))
def fitpred(cols_a, cols_b=None):
    pass
def ll_of(y,p): p=np.clip(p,1e-4,1-1e-4); return y*np.log(p)+(1-y)*np.log(1-p)
res={}
def addmodel(name,cols,offset_z=False):
    if cols is None:
        pr=np.clip(D2.p,0.005,0.995)
    elif offset_z:
        m=glm(D1,cols,offset=D1.z); X=sm.add_constant(D2[cols],has_constant='add') if cols else np.ones((len(D2),1)); pr=expit(np.asarray(X@m.params)+D2.z)
    else:
        m=glm(D1,cols); X=sm.add_constant(D2[cols],has_constant='add'); pr=expit(np.asarray(X@m.params))
    res[name]=ll_of(D2.y.values,np.asarray(pr))
addmodel('raw',None)
addmodel('const_a',[],offset_z=True)
addmodel('a+bz',['z'])
addmodel('lead:a(ll)',['ll'],offset_z=True)
addmodel('age:b(la)',['z','la_z'])
addmodel('age:b(la),a(la)',['z','la','la_z'])
addmodel('lead a(ll)+age b(la)',['ll','z','la_z'])
addmodel('lead a(ll)+lead b(ll)',['ll','z','ll_z'])
# per-lead independent maps (Craftsman style)
pr=np.zeros(len(D2))
for N in LEADS:
    g1=D1[D1.lead==N]; msk=(D2.lead==N).values
    if len(g1)<200: pr[msk]=np.clip(D2.p[msk],.005,.995); continue
    m=glm(g1,['z']); pr[msk]=expit(m.params['const']+m.params['z']*D2.z[msk])
res['per-lead 2par']=ll_of(D2.y.values,pr)
D2=D2.reset_index(drop=True)
wk=pd.factorize(D2.wk)[0]; G=wk.max()+1; rng=np.random.default_rng(0)
base=res['raw']
print('--- D2 mean log-loss gain over raw price (per row; + is better); 95% CI by end-week bootstrap')
for k,v in res.items():
    diff=v-base; W=np.bincount(wk,diff,G); Nn=np.bincount(wk,None,G)
    bs=[]
    for _ in range(1000):
        i=rng.integers(0,G,G); bs.append(W[i].sum()/Nn[i].sum())
    print(f'{k:28s} {diff.mean():+.5f}  [{np.percentile(bs,2.5):+.5f},{np.percentile(bs,97.5):+.5f}]')
