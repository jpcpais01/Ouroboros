"""E3c: crypto 'above' favourites NO: day-level structure (is it a few crash days = beta?)."""
import sys; sys.path.insert(0,'.')
from heretic_T012_lib import *
d=load(); q=d.question.fillna("").str.lower()
c=d[q.str.contains("price of")&q.str.contains("bitcoin|ethereum|solana|xrp")&q.str.contains("above|more than|greater")&d.p_s3.notna()&(d.p_s3>=0.5)&(d.p_s3<0.97)].copy()
prof,cost=trade(c,"p_s3","no"); c["prof"]=prof
g=c.groupby("endday").agg(n=("prof","size"),m=("prof","mean"),s=("prof","sum"),y=("y","mean"),p=("p_s3","mean"))
print("days",len(g),"share days with mean profit>0 %.2f"%(g.m>0).mean(),"median day mean %.3f"%g.m.median(),"mean (market-weighted) %.3f"%c.prof.mean())
print("top 5 days share of total profit: %.2f"%(g.s.sort_values(ascending=False).head(5).sum()/g.s.sum()))
print("days where freq(y)<mean p (NO wins more than priced):",(g.y<g.p).mean().round(2))
g["bad"]=g.y>g.p   # days when favourites came in more than priced
print(g.sort_values("s").head(5)); print(g.sort_values("s").tail(8))
# trimmed: remove top 5 profit days
cc=c[~c.endday.isin(g.s.sort_values(ascending=False).head(5).index)]
r=evaluate(cc,"p_s3","no"); print("without top-5 days: n=%d net=%+.4f se=%.4f t=%.2f"%(r['n'],r['net'],r['se'],r['t']))
log(id="E3c_trim5",family="E3c",desc="crypto above fav NO p_s3 [.5,.97) minus top5 end-days",n=r['n'],ncl=r['ncl'],net=r['net'],se=r['se'],t=r['t'])
