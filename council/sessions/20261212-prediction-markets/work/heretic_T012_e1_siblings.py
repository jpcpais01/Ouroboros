"""E1: within-event structure of neg-risk events (sampled legs only; the sample is a random subset so legs are missing).
   Sub-basket identity: for mutually exclusive legs, sum_i y_i <= 1 for ANY subset, so NO-basket on sampled legs pays >= k-1 for certain."""
import sys; sys.path.insert(0,'.')
from heretic_T012_lib import *
d=load(); nr=d[d.neg_risk].copy()
print("neg-risk markets",len(nr),"events",nr.event.nunique())
res=[]
for col in ["p_s1","p_s3","p_s7","p_s14","p_a7","p_a14"]:
    x=nr[nr[col].notna()].copy()
    g=x.groupby("event")
    x["k"]=g[col].transform("size"); x["S"]=g[col].transform("sum"); x["Sy"]=g.y.transform("sum")
    # (a) event-level NO-basket on events with k>=2 : profit = S - Sy - k*hs   (deterministic part S-1-k*hs if Sy==1 ... lower bound S-1-k*hs)
    ev=x[x.k>=2].groupby("event").agg(k=("k","first"),S=("S","first"),Sy=("Sy","first"),endday=("endday","first"),half=("half","first"))
    ev["lb"]=ev.S-1-ev.k*HS               # guaranteed profit lower bound (zero-variance part)
    ev["real"]=ev.S-ev.Sy-ev.k*HS         # realised
    ev["cap"]=ev.k-ev.S+ev.k*HS
    print(f"\n== {col}: events k>=2: {len(ev)}; mean S {ev.S.mean():.3f}; share S>1: {(ev.S>1).mean():.3f}; share lb>0: {(ev.lb>0).mean():.4f} (n={int((ev.lb>0).sum())})")
    print("   realised mean profit per event of NO-basket, all k>=2 events: %.4f  per $cap %.4f"%(ev.real.mean(),ev.real.sum()/ev.cap.sum()))
    ev["Sbin"]=pd.cut(ev.S,[0,.5,.8,.95,1.05,1.2,5])
    print(ev.groupby("Sbin",observed=True).agg(n=("S","size"),S=("S","mean"),Sy=("Sy","mean"),real=("real","mean")).round(3).to_string())
    # (b) gap y-p of leg by sibling-sum bucket
    x["gap"]=x.y-x[col]
    x["Sother"]=x.S-x[col]
    for lo,hi in [(0,0.3),(0.3,0.7),(0.7,1.0),(1.0,5)]:
        k=(x.Sother>=lo)&(x.Sother<hi)&(x.k>=2)
        if k.sum()>50:
            m,se=se_cluster(x.gap[k].values,cl(x[k])); print(f"   leg gap y-p | sibling-sum in [{lo},{hi}): n={k.sum():5d} gap={m:+.4f} se={se:.4f}")
    # (c) rank within event (k>=3)
    y3=x[x.k>=3].copy(); y3["rank"]=y3.groupby("event")[col].rank(ascending=False,method="first"); y3["isfav"]=y3["rank"]==1; y3["islast"]=y3["rank"]==y3.k
    for nm,k in [("favourite",y3.isfav),("longest-shot",y3.islast),("middle",~(y3.isfav|y3.islast))]:
        s=y3[k]; m,se=se_cluster(s.gap.values,cl(s)); print(f"   k>=3 {nm:12s}: n={len(s):5d} meanp={s[col].mean():.3f} gap={m:+.4f} se={se:.4f}")
