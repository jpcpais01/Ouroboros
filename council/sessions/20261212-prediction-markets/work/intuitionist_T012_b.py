from intuitionist_T012_common import *
import re
d=load('polymarket'); S=stack(d)
q=S.q.fillna('').str.lower()
S['bydate']=q.str.contains(r'\bby\b|\bbefore\b|\bin 20\d\d\b|\bduring\b|\bend of\b|\bwill .* (hit|reach|win|announce|release|launch|ban|resign)',regex=True)
S['onday']=q.str.contains(r'\bon (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)|up or down|above|below|between|close at|highest|lowest',regex=True)
print(S.bydate.mean(),S.onday.mean())
S['cat']=np.select([q.str.contains('bitcoin|btc|eth|ethereum|solana|xrp|crypto|price of'),q.str.contains(' vs\.? | vs |nba|nfl|mlb|nhl|spread|o/u|win on 20|map|set |match'),q.str.contains('say |mention|tweet|post')],['crypto','sports','social'],'other')
print(S.cat.value_counts())
for lab,g in [('crypto',S.cat=='crypto'),('sports',S.cat=='sports'),('social',S.cat=='social'),('other',S.cat=='other'),('negrisk',S.negrisk==1),('single',S.negrisk==0)]:
    sub=S[g]; out=[]
    for lo,hi in [(1,3),(7,14),(30,90)]:
        gg=sub[(sub.lead>=lo)&(sub.lead<=hi)]
        if len(gg)<400: out.append((lo,len(gg),np.nan,np.nan));continue
        m=glm(gg,[],offset=gg.z); out.append((f'{lo}-{hi}',len(gg),round(m.params.iloc[0],3),round(m.bse.iloc[0],3)))
    print(lab,out)
# price level dependence of the lead>=30 intercept: bucketed gap in logit-offset fits
for lo,hi in [(1,3),(7,14),(30,180)]:
    gg=S[(S.lead>=lo)&(S.lead<=hi)]
    out=[]
    for a,b in [(0,.05),(.05,.2),(.2,.5),(.5,.8),(.8,.95),(.95,1.01)]:
        g3=gg[(gg.p>=a)&(gg.p<b)]
        out.append((a,len(g3),round((g3.y-g3.p).mean(),4), round(((g3.y-g3.p).mean()/ (g3.p*(1-g3.p)).mean()),3)))
    print('lead',lo,hi,out)
