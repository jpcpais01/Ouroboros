"""heretic_T012 lib. DISCOVERY ONLY. Ex-ante columns only (p_s*, p_a*, question text, end_sched, event structure)."""
import os, csv, numpy as np, pandas as pd
HOME=os.environ.get("PM_HOME","/home/user/pmdata"); WORK=os.path.dirname(os.path.abspath(__file__))
LEDGER=WORK+"/heretic_T012_ledger.csv"
HS=0.02   # half spread (task requirement)
def load():
    d=pd.read_csv(f"{HOME}/discovery/polymarket.csv.gz",low_memory=False)
    d["endday"]=(d.t_end//86400).astype(int)
    d["endweek"]=d.endday//7
    med=d.t_end.median(); d["half"]=np.where(d.t_end<med,1,2)
    d["event"]=d.event.fillna(d.id)
    return d
def cl(d,key="endday"): return pd.factorize(d[key])[0]
def se_cluster(x,c):
    """SE of mean of x with clusters c (sum within cluster, independent clusters)"""
    x=np.asarray(x,float); n=len(x); m=x.mean(); G=c.max()+1
    S=np.bincount(c,x-m,G); return m, np.sqrt(G/max(G-1,1)*(S**2).sum())/n
def trade(d,pcol,side,hs=HS):
    """per-contract net profit of buying `side` at ask = mid(+/-)hs, no fee. returns profit array, cost array"""
    p=d[pcol].values; y=d.y.values
    if side=="yes": cost=p+hs; prof=y-cost
    else: cost=(1-p)+hs; prof=(1-y)-cost
    return prof,cost
def evaluate(d,pcol,side,hs=HS,key="endday"):
    """returns dict: n, ncl, mean net per contract, se (cluster by key), per dollar, halves"""
    d=d[d[pcol].notna()]
    d=d[(d[pcol]+ (hs if side=="yes" else 0) < 1) & ((1-d[pcol])+(hs if side=="no" else 0) < 1+1e-9)]
    if len(d)<30: return dict(n=len(d))
    prof,cost=trade(d,pcol,side,hs); c=cl(d,key)
    m,se=se_cluster(prof,c)
    out=dict(n=len(d),ncl=int(c.max()+1),net=m,se=se,t=m/se if se>0 else np.nan,perdollar=prof.sum()/cost.sum(),
             gross=(prof+hs).mean())
    for h in (1,2):
        k=(d.half==h).values
        if k.sum()>=20:
            mm,ss=se_cluster(prof[k],cl(d[k],key)); out[f"net_h{h}"]=mm; out[f"se_h{h}"]=ss; out[f"n_h{h}"]=int(k.sum())
    return out
def log(**kw):
    new=not os.path.exists(LEDGER)
    with open(LEDGER,"a",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["id","family","desc","n","ncl","net","se","t","net_h1","net_h2","n_h1","n_h2","note"],extrasaction="ignore")
        if new: w.writeheader()
        w.writerow(kw)
