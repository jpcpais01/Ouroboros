"""E6b: contrast of top sampled sibling vs other legs at the same price, event-level; logistic calibration with top-indicator, clustered by end-day."""
import sys; sys.path.insert(0,'.'); sys.path.insert(0,'.')
from heretic_T012_lib import *
sys.path.insert(0,WORK); from craftsman_T009_common import logit_calib, expit, logit
d=load(); nr=d[d.neg_risk].copy()
for col in ["p_s1","p_s3","p_s7"]:
    x=nr[nr[col].notna()].copy(); g=x.groupby("event"); x["k"]=g[col].transform("size"); x["rk"]=g[col].rank(ascending=False,method="first")
    x["Sother"]=g[col].transform("sum")-x[col]
    z=x[(x.k>=3)&(x[col]>=0.15)&(x[col]<0.9)]
    for nm,t in [("rank1",z[z.rk==1]),("rank>=2",z[z.rk>=2])]:
        r=evaluate(t,col,"no"); print(f"{col} k>=3, p in [.15,.9): {nm:8s} n={r['n']:4d} meanp={t[col].mean():.3f} gap(gross NO)={r['gross']:+.4f} net={r['net']:+.4f} t={r['t']:+.2f}")
    # logistic with top indicator (event-sibling-aware), all legs k>=3
    zz=x[(x.k>=3)&(x[col]>0.005)&(x[col]<0.995)].copy(); c=cl(zz)
    X=np.column_stack([np.ones(len(zz)),logit(zz[col].values),(zz.rk==1).astype(float)]); y=zz.y.values.astype(float)
    b=np.array([0,1,0.]); 
    for _ in range(40):
        mu=expit(X@b); W=mu*(1-mu)+1e-9; H=X.T@(X*W[:,None]); step=np.linalg.solve(H,X.T@(y-mu)); b=b+step
        if abs(step).max()<1e-9: break
    mu=expit(X@b); W=mu*(1-mu)+1e-9; Hi=np.linalg.inv(X.T@(X*W[:,None])); G=c.max()+1; S=np.zeros((G,3)); np.add.at(S,c,X*(y-mu)[:,None]); cov=Hi@(S.T@S)@Hi*G/(G-1)
    print(f"   logit y = a + b logit p + c*1[rank1]:  a={b[0]:+.3f}  b={b[1]:.3f}  c={b[2]:+.3f} (se {np.sqrt(cov[2,2]):.3f}, z={b[2]/np.sqrt(cov[2,2]):+.2f})  n={len(zz)}")
    log(id=f"E6b_{col}",family="E6b_favleg",desc=f"logit coefficient on 1[top sibling] {col}",n=len(zz),ncl=int(G),net=b[2],se=np.sqrt(cov[2,2]),t=b[2]/np.sqrt(cov[2,2]))
