# Exact first-moment thresholds t1 (MRCA: 2N pi_t=1) and t2 (IAP: 2N beta_t=1) from the exact two-type chain, r=1.
import numpy as np, sys
from scipy.stats import binom
def run(N,TM=40):
    S=N+1; k=np.arange(S)
    a=np.arange(S)[:,None]/N; b=np.arange(S)[None,:]/N
    pF=(1-(1-a)*(1-b)).reshape(-1); pM=(a*np.ones_like(b)).reshape(-1)
    B1=binom.pmf(k[None,:],N,pF[:,None]); B2=binom.pmf(k[None,:],N,pM[:,None])
    out={}
    res=[]
    for (a0,b0) in [(1,0),(0,1)]:
        P=np.zeros((S,S));P[a0,b0]=1
        r=[]
        for t in range(TM+1):
            r.append((P[N,N],1-P[N,N]-P[0,0]))
            Pf=P.reshape(-1)
            P=B1.T@(Pf[:,None]*B2)
        res.append(np.array(r))
    pi=N*(res[0][:,0]+res[1][:,0]); be=N*(res[0][:,1]+res[1][:,1])
    return pi,be
def cross(v,dec):
    # log-linear interpolated crossing of 1
    for t in range(1,len(v)):
        if (not dec and v[t]>=1 and v[t-1]<1) : return t-1+(0-np.log(v[t-1]))/(np.log(v[t])-np.log(v[t-1]))
        if dec and v[t]<=1 and v[t-1]>1: return t-1+(np.log(v[t-1]))/(np.log(v[t-1])-np.log(v[t]))
for N in [int(x) for x in sys.argv[1:]]:
    pi,be=run(N)
    print(N,"t1(MRCA first-moment)=%.3f  t2(IAP first-moment)=%.3f  ln N/ln phi=%.3f"%(cross(pi,False),cross(be,True),np.log(N)/np.log((1+5**.5)/2)),flush=True)
