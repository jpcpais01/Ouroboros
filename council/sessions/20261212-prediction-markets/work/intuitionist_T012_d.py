from intuitionist_T012_common import *
d=load('polymarket'); S=stack(d)
S['la_z']=S.z*S.la; S['ll_z']=S.z*S.ll; S['z0_la']=S.z0*S.la
# 1. replication of the age/lead laws in D1/D2 and with end-week clustering
med=S.end.median()
for lab,g in [('ALL',S),('D1',S[S.end<med]),('D2',S[S.end>=med])]:
    for grp in ('event','wk'):
        m=glm(g,['ll','z','la_z','ll_z'],groups=grp)
        print(lab,grp,'a_ll %.3f(%.3f)  b0 %.3f  b_la %.3f(%.3f)  b_ll %.3f(%.3f)'%(m.params['ll'],m.bse['ll'],m.params['z'],m.params['la_z'],m.bse['la_z'],m.params['ll_z'],m.bse['ll_z']))
# 2. seed (p_first==0.5) vs others, gap by age clock p_a
print('--- gap y-p_a at age a, markets with p_a in [.3,.7]; seed = p_first==0.5')
rows=[]
for N in [1,3,7,14,30]:
    c=f'p_a{N}'; x=d.dropna(subset=[c]); x=x[(x[c]>=.3)&(x[c]<=.7)]
    for lab,m_ in [('seed0.5',x.p_first==0.5),('other',x.p_first!=0.5)]:
        g=x[m_]; gap=g.y-g[c]; cl=pd.factorize(g.event.astype(str))[0]
        S_=np.bincount(cl,gap-gap.mean()); se=np.sqrt((S_**2).sum())/len(g)
        rows.append((N,lab,len(g),round(gap.mean(),3),round(se,3),round(g[c].mean(),3)))
print(pd.DataFrame(rows,columns=['age','grp','n','gap','se','meanp']))
# 3. z0 coefficient conditional on z at young ages vs seed flag
A=[]
for N in [1,3,7,14,30,90]:
    c=f'p_a{N}'; x=d.dropna(subset=[c]).copy(); x['z']=logit(x[c]); x['z0']=logit(x.p_first); x['seed']=(x.p_first==0.5).astype(float)
    x=x[x.life_sched_days>N+0.5]
    if N==1: x=x.copy()
    m=glm(x.assign(wk=(x.end_sched//604800).astype(int)),['z','z0'],groups='wk') if False else None
    xx=x.assign(wk=(x.end_sched//604800).astype(int),event=x.event.astype(str))
    m=glm(xx,['z','z0'],groups='wk'); A.append((N,len(xx),m.params['z'],m.bse['z'],m.params['z0'],m.bse['z0']))
print('--- y ~ z(p_a at age N) + z0(p_first): coefficient on seed price (cluster end-week)'); print(pd.DataFrame(A,columns=['age','n','b_z','se','b_z0','se0']).round(3))
