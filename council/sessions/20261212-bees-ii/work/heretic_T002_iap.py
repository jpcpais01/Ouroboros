# Heretic T002: IAP first-moment: P(some A at depth T has 0<D_T(A)<full) <= N*P_F(bad_T)+rN*P_M(bad_T)
# bad_T = chain alive (f+m>0) and not full at step T.
import numpy as np
rng=np.random.default_rng(7)
def bad_probs(N,r,start,nchains,Tlist):
    Nm=int(r*N)
    f=np.full(nchains,1 if start=='F' else 0,dtype=np.int64)
    m=np.full(nchains,0 if start=='F' else 1,dtype=np.int64)
    res={}
    for k in range(1,max(Tlist)+1):
        p=1-(1-f/N)*(1-m/Nm)
        f,m=rng.binomial(N,np.clip(p,0,1)),rng.binomial(Nm,np.clip(f/N,0,1))
        if k in Tlist:
            alive=(f+m>0); full=(f==N)&(m==Nm)
            res[k]=(alive&~full).mean()
    return res
for N,nch in [(100,4*10**6),(1000,4*10**6),(10000,4*10**6),(100000,4*10**6)]:
    Tl=list(range(10,90))
    bF=bad_probs(N,1.0,'F',nch,Tl); bM=bad_probs(N,1.0,'M',nch,Tl)
    ub={T:N*bF[T]+N*bM[T] for T in Tl}
    # first T after which ub<1 (and stays)
    Tstar=None
    for T in Tl:
        if ub[T]<1: Tstar=T;break
    print(N,"first T with unionbound<1:",Tstar,[(T,round(ub[T],3)) for T in Tl if 0<ub[T]<60][:10],flush=True)
