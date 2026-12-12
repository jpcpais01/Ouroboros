# Hybrid (exact Poisson chain for the early phase, mean-field u-recursion, Poisson final step) first-moment
# threshold  T_hyb(N) = crossing of  (N_F P_F(t) + N_M P_M(t)) = 1,  r=1.
# P_x(t) = probability that one individual's descendant set covers everybody t generations later.
import numpy as np, math, sys
from scipy.stats import poisson
def early_dist(k0, Fmax):
    out={}
    S=np.arange(2*Fmax+1); Fv=np.arange(Fmax+1)
    pm=poisson.pmf(Fv[None,:], S[:,None])        # pois[S,F']
    pf=poisson.pmf(Fv[None,:], Fv[:,None])       # pois[F,M']
    for name,start in (('F',(1,0)),('M',(0,1))):
        P=np.zeros((Fmax+1,Fmax+1)); P[start]=1.0
        for k in range(k0):
            G=np.zeros((Fmax+1,2*Fmax+1))
            for F in range(Fmax+1):
                G[F,F:F+Fmax+1]=P[F,:]
            H=G@pm                               # H[F,F']
            P=H.T@pf                             # P'[F',M']=sum_F H[F,F'] pois[F,M']
        out[name]=P
    return out
def finish(F,M,N,tmax):
    """deterministic mean-field from fractions; returns list of (a_F,u_F,u_M) 'uncovered expected' at each step"""
    fF=F/N; fM=M/N; uF=None
    res=[]
    for s in range(tmax):
        # uncovered fractions at this step; use f while f small, u when f large
        if fF<0.5 and fM<0.5 and uF is None:
            res.append((1-fF,1-fM,fF,fM))   # cheap
            fF,fM=fF+fM-fF*fM, fF
        else:
            if uF is None: uF,uM=1-fF,1-fM
            res.append((uF,uM,None,None))
            uF,uM=uF*uM,uF
    return res
def Tthresh(N,k0=7,Fmax=None,dist=None):
    if dist is None: dist=early_dist(k0,Fmax)
    pF,pM=dist["F"],dist["M"]; Fmax=pF.shape[0]-1
    Fi,Mi=np.meshgrid(np.arange(Fmax+1),np.arange(Fmax+1),indexing='ij')
    mask=(pF+pM)>0
    idx=np.argwhere(mask)
    # for each state evolve; vectorised over states
    Fa=Fi[mask].astype(float)/N; Ma=Mi[mask].astype(float)/N
    wF=pF[mask]; wM=pM[mask]
    fF,fM=Fa.copy(),Ma.copy()
    uF=np.ones_like(fF)*np.nan; uM=uF.copy(); useu=np.zeros(len(fF),bool)
    logv=[]
    t=k0
    prev=None
    while t<k0+2000:
        # prob full at t+1 given state at t: exp(-N(uF*uM + uF)) for females, males: uF (r=1) -> N each
        U_F=np.where(useu,uF,1-fF); U_M=np.where(useu,uM,1-fM)
        expo=N*(U_F*U_M+U_F)
        lw=np.log(wF)+(-expo); lm=np.log(wM)+(-expo)
        allv=np.concatenate([lw,lm]); mx=allv.max()
        tot_log=math.log(N)+mx+math.log(np.exp(allv-mx).sum())
        logv.append((t+1,tot_log))
        if tot_log>0.0 and len(logv)>1: break
        # advance
        nfF=np.where(useu,fF,fF+fM-fF*fM); nfM=np.where(useu,fM,fF)
        nuF=np.where(useu,uF*uM,np.nan); nuM=np.where(useu,uF,np.nan)
        sw=(~useu)&((nfF>0.5)|(nfM>0.5))
        nuF=np.where(sw,1-nfF,nuF); nuM=np.where(sw,1-nfM,nuM)
        useu=useu|sw
        fF,fM,uF,uM=nfF,nfM,nuF,nuM
        t+=1
    (t1,v1),(t2,v2)=logv[-2],logv[-1]
    l1,l2=v1,v2
    return t1+(0-l1)/(l2-l1)
if __name__=="__main__":
    K0=int(sys.argv[1]); FM=int(sys.argv[2])
    dist=early_dist(K0,FM)
    print("k0",K0,"Fmax",FM,"mass retained F,M:",dist['F'].sum(),dist['M'].sum())
    lp=math.log((1+5**.5)/2)
    for e in (3,4,5,6,8,10,15,20,30):
        N=10.0**e
        T=Tthresh(N,k0=K0,dist=dist)
        print("N=1e%d  T_hyb=%.3f  lnN/lnphi=%.3f  offset=%.3f"%(e,T,math.log(N)/lp,T-math.log(N)/lp),flush=True)
