# Exact first-moment curve for the binomial chain, N females and N males (r=1). Pruned DP over (F,M).
# S(t)=N*(P_F(t)+P_M(t)) ; t1 by log-linear interpolation of ln S at ln S=0.
import numpy as np, sys, math, time
from scipy.stats import binom
import scipy.sparse as sp
def run(N,thr=1e-24,tmax=200):
    Fv=np.arange(N+1)
    BM=binom.pmf(Fv[None,:],N,(Fv/N)[:,None])           # BM[F,M'] = Bin(M';N,F/N)
    out=[]
    for start in ((1,0),(0,1)):
        P=np.zeros((N+1,N+1)); P[start]=1.0; full=[]
        for k in range(1,tmax):
            idx=np.argwhere(P>thr)
            H=np.zeros((N+1,N+1))
            Fi,Mi=idx[:,0],idx[:,1]
            p=1-(1-Fi/N)*(1-Mi/N); wts=P[Fi,Mi]
            for c0 in range(0,len(Fi),1500):
                sl=slice(c0,c0+1500)
                pm=binom.pmf(Fv[None,:],N,p[sl][:,None])*wts[sl][:,None]
                A=sp.csr_matrix((np.ones(pm.shape[0]),(Fi[sl],np.arange(pm.shape[0]))),shape=(N+1,pm.shape[0]))
                H+=A@pm
            P=H.T@BM
            full.append(P[N,N])
            if P[N,N]>0.5*(1-1e-3) and k>5 and len(full)>3 and abs(full[-1]-full[-2])<1e-6: break
        out.append(np.array(full))
    return out
def t1(N,thr=1e-24):
    a,b=run(N,thr); L=min(len(a),len(b)); S=N*(a[:L]+b[:L])
    pts=[(k+1,S[k]) for k in range(L)]
    for i in range(1,L):
        if S[i]>=1 and S[i-1]>0:
            la,lb=math.log(S[i-1]),math.log(S[i]); return (i)+(0-la)/(lb-la),pts
if __name__=="__main__":
    N=int(sys.argv[1]); t0=time.time()
    THR=float(sys.argv[2]) if len(sys.argv)>2 else 1e-24; r,pts=t1(N,THR); print("N",N,"t1_exact",r,"time",time.time()-t0)
    for k,s in pts[:int(r)+3]: print(k,s)
