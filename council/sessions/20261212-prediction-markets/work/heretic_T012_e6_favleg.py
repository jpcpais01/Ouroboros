"""E6: the favourite among sampled siblings of a neg-risk event is overpriced by ~4pp (E1). Tradable? NO on the top leg, 2c half-spread, halves, end-day clusters, non-crypto and crypto, by k."""
import sys; sys.path.insert(0,'.')
from heretic_T012_lib import *
d=load(); nr=d[d.neg_risk].copy()
q=nr.question.fillna("").str.lower(); nr["crypto"]=q.str.contains("price of")&q.str.contains("bitcoin|ethereum|solana|xrp")
nr["sport"]=q.str.contains(r"win on \d{4}-\d{2}-\d{2}")
for col in ["p_s1","p_s3","p_s7","p_a7"]:
    x=nr[nr[col].notna()].copy(); g=x.groupby("event"); x["k"]=g[col].transform("size"); x["rk"]=g[col].rank(ascending=False,method="first")
    top=x[(x.rk==1)&(x.k>=3)]
    for nm,t in [("all k>=3",top),("non-crypto k>=3",top[~top.crypto]),("crypto k>=3",top[top.crypto]),("sport(win on date) k>=3",top[top.sport]),("non-crypto non-sport k>=3",top[~top.crypto&~top.sport]),("k==2 top",x[(x.rk==1)&(x.k==2)])]:
        for lo,hi in [(0.2,0.9)]:
            tt=t[(t[col]>=lo)&(t[col]<hi)]
            if len(tt)<60: continue
            r=evaluate(tt,col,"no")
            print(f"{col:5s} {nm:26s} NO top leg p in [{lo},{hi}): n={r['n']:4d} ncl={r['ncl']:3d} gross={r['gross']:+.4f} net={r['net']:+.4f} se={r['se']:.4f} t={r['t']:+.2f} h1={r.get('net_h1',np.nan):+.3f} h2={r.get('net_h2',np.nan):+.3f}")
            log(id=f"E6_{col}_{nm}",family="E6_favleg",desc=f"NO on top sampled sibling {nm} {col}",n=r['n'],ncl=r['ncl'],net=r['net'],se=r['se'],t=r['t'],net_h1=r.get('net_h1'),net_h2=r.get('net_h2'))
