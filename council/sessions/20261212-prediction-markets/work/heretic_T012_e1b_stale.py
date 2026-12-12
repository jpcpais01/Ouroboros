"""E1b: are the sampled-sibling sum>1 'arbitrages' stale 0.5 seeds? Exclude events with any leg priced at exactly p_first/0.5 default."""
import sys; sys.path.insert(0,'.')
from heretic_T012_lib import *
d=load(); nr=d[d.neg_risk]
rows=[]
for col in ["p_s1","p_s3","p_s7","p_s14","p_a3","p_a7","p_a14"]:
    x=nr[nr[col].notna()].copy(); g=x.groupby("event")
    x["k"]=g[col].transform("size"); x["S"]=g[col].transform("sum"); x["Sy"]=g.y.transform("sum")
    x["seed"]=(x[col]==0.5)
    x["anyseed"]=x.groupby("event").seed.transform("max")
    ev=x[x.k>=2].groupby("event").agg(k=("k","first"),S=("S","first"),Sy=("Sy","first"),endday=("endday","first"),half=("half","first"),anyseed=("anyseed","first"))
    ev["lb"]=ev.S-1-ev.k*HS; ev["real"]=ev.S-ev.Sy-ev.k*HS; ev["cap"]=ev.k-ev.S+ev.k*HS
    for nm,sub in [("all",ev),("anyseed",ev[ev.anyseed]),("noseed",ev[~ev.anyseed])]:
        a=sub[sub.lb>0]
        print(f"{col:6s} {nm:8s} events={len(sub):5d} lb>0: n={len(a):3d}  mean realised profit/event={a.real.mean() if len(a) else float('nan'):+.3f}  ret per $cap={a.real.sum()/a.cap.sum() if len(a) else float('nan'):+.3f}")
        log(id=f"E1b_{col}_{nm}",family="E1b_basket",desc=f"NO-basket on neg-risk events, sampled legs, S-1>k*hs, {nm}",n=len(a),ncl=a.endday.nunique(),net=a.real.mean() if len(a) else np.nan,note="per event; deterministic part lb")
# also: price exactly 0.5 prevalence by clock and win rate
for col in ["p_s1","p_s3","p_s7","p_s14","p_a1","p_a3","p_a7"]:
    k=(d[col]==0.5); print(col,"share at exactly 0.5:",round(k.mean(),4),"n=",int(k.sum()),"y rate",round(d.y[k].mean(),3),"neg_risk share",round(d.neg_risk[k].mean(),3))
