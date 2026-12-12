from intuitionist_T012_common import *
d=load('polymarket'); d['wk']=(d.end_sched//604800).astype(int)
print('--- K6 region: p_a_N in [.35,.95), gap by neg_risk')
rows=[]
for N in [1,3,7]:
    c=f'p_a{N}'; x=d.dropna(subset=[c]); x=x[(x[c]>=.35)&(x[c]<.95)]
    for nr in (False,True):
        g=x[x.neg_risk==nr]; gap=g.y-g[c]; cl=pd.factorize(g.wk)[0]; s=np.sqrt((np.bincount(cl,gap-gap.mean())**2).sum())/len(g)
        rows.append((N,nr,len(g),g.event.nunique(),round(gap.mean(),4),round(s,4)))
print(pd.DataFrame(rows,columns=['age','negrisk','n','events','gap','se_wk']))
S=stack(d)
S['la_z']=S.z*S.la
print('--- singles only / legs only: age slope law and intercept vs age')
for nr in (0,1):
    g=S[S.negrisk==nr]; m=glm(g,['z','la_z'],groups='wk'); m2=glm(g,['la','z','la_z'],groups='wk')
    print('negrisk',nr,len(g),'b0 %.3f b_la %.3f (se %.3f)  | intercept slope in la %.3f (se %.3f)'%(m.params['z'],m.params['la_z'],m.bse['la_z'],m2.params['la'],m2.bse['la']))
