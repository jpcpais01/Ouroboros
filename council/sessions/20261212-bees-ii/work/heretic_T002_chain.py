# Heretic T002: single-ancestor descendant-count Markov chain (exact, binomial) and the first-moment union bound
# P(T_MRCA<=T) <= N*P_F(tau<=T) + rN*P_M(tau<=T).  Compare quantile T* with exact pedigree MRCA data.
import numpy as np, sys
rng=np.random.default_rng(1)
def run(N,r,start,nchains,Tmax):
    Nm=int(r*N)
    f=np.full(nchains,1 if start=='F' else 0,dtype=np.int64)
    m=np.full(nchains,0 if start=='F' else 1,dtype=np.int64)
    tau=np.full(nchains,10**9)
    alive=np.ones(nchains,bool)
    for k in range(1,Tmax+1):
        p=1-(1-f/N)*(1-m/Nm)
        f2=rng.binomial(N,np.clip(p,0,1)); m2=rng.binomial(Nm,np.clip(f/N,0,1))
        f,m=f2,m2
        full=(f==N)&(m==Nm)&(tau>k)
        tau[full]=k
    return tau
if __name__=="__main__":
    r=1.0
    for N,nch in [(100,2*10**6),(1000,2*10**6),(10000,2*10**6),(100000,2*10**6)]:
        Tmax=60
        tF=run(N,r,'F',nch,Tmax); tM=run(N,r,'M',nch,Tmax)
        out=[]
        for T in range(5,50):
            pF=(tF<=T).mean(); pM=(tM<=T).mean()
            ub=N*pF+r*N*pM
            out.append((T,ub))
        # smallest T with union bound >=0.5 and >=1
        def q(th):
            for T,ub in out:
                if ub>=th: return T
        print(N,"T*(ub>=0.5)=",q(0.5),"T*(ub>=1)=",q(1),"T*(ub>=5)=",q(5),[ (T,round(ub,3)) for T,ub in out if 0<ub<50][:8], flush=True)
