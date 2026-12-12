from intuitionist_T012_common import *
from scipy.optimize import minimize
d=load('polymarket'); S=stack(d).reset_index(drop=True)
S['la_z']=S.z*S.la
# A. singles premium: replication
med=S.end.median()
print('--- intercept (offset z, slope 1) singles vs legs, by half and lead class')
rows=[]
for lab,g in [('ALL',S),('D1',S[S.end<med]),('D2',S[S.end>=med])]:
    for nr,nm in [(0,'single'),(1,'legs')]:
        for lo,hi in [(1,3),(7,30),(31,200)]:
            x=g[(g.negrisk==nr)&(g.lead>=lo)&(g.lead<=hi)]
            if len(x)<300: continue
            m=glm(x,[],groups='wk',offset=x.z); rows.append((lab,nm,f'{lo}-{hi}',len(x),round(m.params.iloc[0],3),round(m.bse.iloc[0],3),round((x.y-x.p).mean(),4)))
print(pd.DataFrame(rows,columns=['half','type','lead','n','a','se_wk','gap']).to_string())
# B. structural relaxation fit: logit f = a + b_inf * z / (1 + kappa exp(-age/tau)) 
y=S.y.values; z=S.z.values; age=S.age.values; negr=S.negrisk.values
def nll(th,idx=None):
    a,an,binf,lk,lt=th; kappa=np.exp(lk); tau=np.exp(lt)
    eta=a+an*negr+binf*z/(1+kappa*np.exp(-age/tau))
    if idx is not None: eta=eta[idx]; yy=y[idx]
    else: yy=y
    return -(yy*eta-np.log1p(np.exp(eta))).sum()
th0=np.array([-0.2,0.25,1.1,np.log(0.4),np.log(8.)])
r=minimize(nll,th0,method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-4,fatol=1e-3))
print('relaxation fit',r.x.round(3),'kappa',np.exp(r.x[3]).round(3),'tau days',np.exp(r.x[4]).round(2),'nll',round(r.fun,1))
# compare with log-linear and constant slope
m1=glm(S.assign(neg=S.negrisk),['neg','z','la_z']); print('loglinear age llf',round(m1.llf,1)); m0=glm(S.assign(neg=S.negrisk),['neg','z']); print('const slope llf',round(m0.llf,1))
# week-bootstrap for tau, kappa, b_inf
wk=pd.factorize(S.wk)[0]; G=wk.max()+1; idx_by=[np.where(wk==g)[0] for g in range(G)]
rng=np.random.default_rng(1); out=[]
for b in range(40):
    gs=rng.integers(0,G,G); idx=np.concatenate([idx_by[g] for g in gs])
    rb=minimize(lambda t:nll(t,idx),r.x,method='Nelder-Mead',options=dict(maxiter=1500,xatol=1e-3,fatol=1e-2)); out.append(rb.x)
out=np.array(out); 
for j,nm in enumerate(['a','a_negrisk','b_inf','ln kappa','ln tau']): print(nm,np.percentile(out[:,j],[2.5,50,97.5]).round(3))
print('tau days CI',np.exp(np.percentile(out[:,4],[2.5,50,97.5])).round(2),'kappa CI',np.exp(np.percentile(out[:,3],[2.5,50,97.5])).round(2))
np.save('intuitionist_T012_relax_theta.npy',r.x)
