from intuitionist_T012_common import *
d=load('polymarket'); S=stack(d)
q=S.q.fillna('').str.lower()
S['cat']=np.select([q.str.contains('bitcoin|btc|ethereum|solana|xrp|crypto|price of'),q.str.contains(r' vs\.? |nba|nfl|mlb|nhl|spread|o/u|map |set |match'),q.str.contains('say |mention|tweet|post')],['crypto','sports','social'],'other')
print(pd.crosstab(S.cat,S.negrisk))
rows=[]
for nr in (0,1):
    for c in ['crypto','sports','social','other']:
        x=S[(S.negrisk==nr)&(S.cat==c)&(S.lead<=7)]
        if len(x)<500: continue
        m=glm(x,[],groups='wk',offset=x.z); rows.append((nr,c,len(x),x.event.nunique(),round(m.params.iloc[0],3),round(m.bse.iloc[0],3),round((x.y-x.p).mean(),4),round(x.y.mean(),3)))
print(pd.DataFrame(rows,columns=['negrisk','cat','n','events','a','se_wk','gap','base']).to_string())
# singles: price-level profile of premium (lead<=7)
x=S[(S.negrisk==0)&(S.lead<=7)]
rows=[]
for a,b in [(0,.05),(.05,.2),(.2,.4),(.4,.6),(.6,.8),(.8,.95),(.95,1.01)]:
    g=x[(x.p>=a)&(x.p<b)]; gap=g.y-g.p; cl=pd.factorize(g.wk)[0]; s=np.sqrt((np.bincount(cl,gap-gap.mean())**2).sum())/len(g)
    rows.append((a,b,len(g),round(gap.mean(),4),round(s,4)))
print(pd.DataFrame(rows,columns=['lo','hi','n','gap','se_wk']))
