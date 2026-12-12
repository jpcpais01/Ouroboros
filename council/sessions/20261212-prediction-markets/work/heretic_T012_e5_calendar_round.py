"""E5: calendar (weekday / scheduled-hour of end), round-number prices, stale prices. gap = y - p_s3 (and p_s7). Omnibus permutation test (max |t| over categories)."""
import sys; sys.path.insert(0,'.')
from heretic_T012_lib import *
rng=np.random.default_rng(12)
d=load()
d["es"]=pd.to_datetime(d.end_sched,unit="s")
d["wd"]=d.es.dt.dayofweek; d["hr"]=d.es.dt.hour
print("scheduled-end hour distribution:",d.hr.value_counts().sort_index().to_dict())
def cat_test(s,col,catcol,nperm=2000,within=None,label=""):
    s=s.copy(); s["gap"]=s.y-s[col]; cats=sorted(s[catcol].unique()); c=cl(s)
    def tstats(lab):
        out=[]
        for k in cats:
            m=(lab==k)
            if m.sum()<40: continue
            # centre on the pooled mean gap so we test heterogeneity
            g=s.gap.values[m]-s.gap.values.mean(); mm,se=se_cluster(g,c[m]); out.append(mm/se if se>0 else 0)
        return np.array(out)
    t0=tstats(s[catcol].values); obs=np.abs(t0).max()
    cnt=0
    lab0=s[catcol].values
    for _ in range(nperm):
        if within=="endday":   # permute labels among markets inside each end-day (keeps day shocks)
            lab=lab0.copy()
            for idx in s.groupby("endday").indices.values():
                lab[idx]=rng.permutation(lab0[idx])
        else:   # permute at cluster (end-day) level
            ed=s.endday.values; u=np.unique(ed); mp=dict(zip(u,rng.permutation([lab0[ed==x][0] for x in u])))
            lab=np.array([mp[x] for x in ed])
        if np.abs(tstats(lab)).max()>=obs: cnt+=1
    pv=(cnt+1)/(nperm+1)
    print(f"  {label}: categories={len(t0)} max|t|={obs:.2f} permutation p={pv:.3f}")
    return obs,pv,len(s),int(c.max()+1)
for col in ["p_s3","p_s7"]:
    s=d[d[col].notna()&(d[col]>0.02)&(d[col]<0.98)]
    print(f"\n### {col}, n={len(s)}")
    # weekday (end-day level label): permute across end-days
    o,p,n,nc=cat_test(s,col,"wd",nperm=1000,label="weekday of scheduled end")
    log(id=f"E5_wd_{col}",family="E5_calendar",desc=f"omnibus max|t| weekday {col}",n=n,ncl=nc,t=o,note=f"perm p={p:.3f}")
    s2=s.copy(); s2["hrb"]=pd.cut(s2.hr,[-1,3,7,11,15,19,23],labels=False)
    o,p,n,nc=cat_test(s2,col,"hrb",nperm=300,within="endday",label="hour-of-day bucket (4h) of scheduled end, within end-day permutation")
    log(id=f"E5_hr_{col}",family="E5_calendar",desc=f"omnibus max|t| hour bucket {col}",n=n,ncl=nc,t=o,note=f"perm p={p:.3f}")
    # round numbers
    ps=s[col].round(4)
    for nm,rs in [("0.5",[0.5]),("0.25/0.75",[0.25,0.75]),("0.1/0.9",[0.1,0.9]),("0.05/0.95",[0.05,0.95]),("0.01/0.99",[0.01,0.99])]:
        k=ps.isin(rs); 
        if k.sum()<40: continue
        # compare with neighbours in price: |p-r|<=0.03 but not round
        nb=np.zeros(len(s),bool)
        for r in rs: nb|=((ps-r).abs()<=0.03).values
        nb&=~k.values
        a=s[k.values]; b=s[nb]
        ga,sa=se_cluster((a.y-a[col]).values,cl(a)); gb,sb=se_cluster((b.y-b[col]).values,cl(b))
        z=(ga-gb)/np.hypot(sa,sb)
        print(f"   round {nm:10s}: n={len(a):4d} gap={ga:+.4f}±{sa:.4f} | neighbours n={len(b):5d} gap={gb:+.4f}±{sb:.4f} | diff z={z:+.2f}")
        log(id=f"E5_round_{nm}_{col}",family="E5_round",desc=f"round {nm} vs neighbours {col}",n=len(a),ncl=int(cl(a).max()+1),net=ga-gb,se=np.hypot(sa,sb),t=z)
# stale: p_s1 == p_s2
s=d.dropna(subset=["p_s1","p_s2"]); s=s[(s.p_s1>0.02)&(s.p_s1<0.98)]
k=(s.p_s1==s.p_s2); a=s[k]; b=s[~k]
ga,sa=se_cluster((a.y-a.p_s1).values,cl(a)); gb,sb=se_cluster((b.y-b.p_s1).values,cl(b))
print(f"\nstale price (p_s1==p_s2): n={len(a)} gap={ga:+.4f}±{sa:.4f}; moved: n={len(b)} gap={gb:+.4f}±{sb:.4f}; diff z={(ga-gb)/np.hypot(sa,sb):+.2f}")
log(id="E5_stale_s1s2",family="E5_stale",desc="p_s1==p_s2 vs moved",n=len(a),ncl=int(cl(a).max()+1),net=ga-gb,se=np.hypot(sa,sb),t=(ga-gb)/np.hypot(sa,sb))
for lo,hi in [(0.02,0.2),(0.2,0.8),(0.8,0.98)]:
    a2=a[(a.p_s1>=lo)&(a.p_s1<hi)]; b2=b[(b.p_s1>=lo)&(b.p_s1<hi)]
    ga,sa=se_cluster((a2.y-a2.p_s1).values,cl(a2)); gb,sb=se_cluster((b2.y-b2.p_s1).values,cl(b2))
    print(f"   [{lo},{hi}): stale n={len(a2)} gap={ga:+.4f}±{sa:.4f} | moved n={len(b2)} gap={gb:+.4f}±{sb:.4f}")
