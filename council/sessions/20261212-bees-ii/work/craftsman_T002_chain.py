# Exact single-individual descendant chain (F_k,M_k) at finite N, r=1, and the union bound
# P(T_MRCA <= t) <= 2N * P(full by t).  Compared with the exact pedigree simulation values of session I.
import numpy as np, sys
from scipy.stats import binom
def run(N, kmax=40):
    # state array P[F,M], F,M in 0..N ; start: female x -> (1,0), male x -> (0,1)
    Fv=np.arange(N+1)
    # transition: F' ~ Bin(N, p(F,M)), p=1-(1-F/N)(1-M/N);  M' ~ Bin(N, F/N), independent
    # stage1: H[F,M,F'] too big for N>200; do via loops over (F,M) with mass>1e-300
    out={}
    for start in ((1,0),(0,1)):
        P=np.zeros((N+1,N+1)); P[start]=1.0
        full=[]
        for k in range(1,kmax+1):
            Q=np.zeros((N+1,N+1))
            idx=np.argwhere(P>1e-300)
            # group by F to share M' distributions
            # G[F,S]: mass at (F,M) ; but p depends on (F,M) not only sum -> do direct
            for F,M in idx:
                m=P[F,M]
                p=1-(1-F/N)*(1-M/N)
                dF=binom.pmf(Fv,N,p); dM=binom.pmf(Fv,N,F/N)
                Q+=m*np.outer(dF,dM)
            P=Q
            full.append(P[N,N])
            if P[N,N]>0.999999: break
        out[start]=np.array(full)
    return out
if __name__=="__main__":
    N=int(sys.argv[1])
    o=run(N)
    pf=0.5*(o[(1,0)]+o[(0,1)])
    for k,v in enumerate(pf,1):
        print(k, "P_full=%.3e"%v, "union bound 2N*P=%.3e"%(2*N*v))
