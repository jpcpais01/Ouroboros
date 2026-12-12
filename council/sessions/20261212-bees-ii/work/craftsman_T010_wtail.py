# Craftsman T010 (C1): exact pmf iteration of the two-type Poisson GW process (r=1, founder = one female)
# Female -> Poisson(1) daughters + Poisson(1) sons ; male -> Poisson(1) daughters.
# So (F',M') | (F,M) ~ Pois(F+M) x Pois(F) independent.   W_k = (F_k + M_k/phi)/phi^k  (martingale), W = lim.
# We compute the exact law of (F_k,M_k) truncated to F,M<K (lost mass tracked), and the tail of W_k.
import numpy as np, sys
from scipy.stats import poisson
K=int(sys.argv[1]) if len(sys.argv)>1 else 1200
kmax=int(sys.argv[2]) if len(sys.argv)>2 else 8
phi=(1+5**.5)/2
lam=np.arange(0,2*K)
Fp=np.arange(K)
P=poisson.pmf(Fp[None,:],lam[:,None])          # P[lam,F']
Q=poisson.pmf(Fp[None,:],Fp[:,None])           # Q[F,M']  Pois(M';F)
p=np.zeros((K,K)); p[1,0]=1.0
res={}
xs=np.array([2,3,5,8,10,12,15,20,25,30,40,50,60])
FF,MM=np.meshgrid(Fp,Fp,indexing='ij')
S=FF+MM/phi
print("K",K,"phi",phi)
for k in range(1,kmax+1):
    A=np.empty((K,K))
    for F in range(K):
        A[F]=p[F]@P[F:F+K]
    p=A.T@Q
    lost=1-p.sum()
    q=p[0,0]
    tails=[]
    for x in xs:
        tails.append(p[S>x*phi**k].sum())
    tails=np.array(tails)
    res[k]=tails
    print(f"k={k} lost={lost:.2e} P(extinct)={q:.6f} maxS/phi^k reachable={ (2*K/ (phi**k)):.1f}")
    print("  x     :",xs)
    print("  P(Wk>x):",np.array2string(tails,precision=3))
    with np.errstate(divide='ignore'):
        print("  -lnP/x :",np.array2string(-np.log(tails)/xs,precision=3))
np.save(f'/home/user/Ouroboros/council/sessions/20261212-bees-ii/work/craftsman_T010_wtail_K{K}.npy',np.array([res[k] for k in res]))
