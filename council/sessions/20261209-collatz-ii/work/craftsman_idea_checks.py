import numpy as np, sys
sys.path.insert(0,'.')
from craftsman_idea_stationary import stationary
mus=stationary(3,14)
# (a) exact L2 identity ||g_k||^2 = ||g_{k-1}||^2 + (2/3) Q_k, Q_k = 3^k P(X - 3X' = 1 mod 3^k)
for k in range(1,15):
    M=3**k; mu=mus[k]; prev=mus[k-1]
    L=np.sum(mu**2)*M; Lp=np.sum(prev**2)*(M//3)
    r=np.arange(M); sel=(r%3==1)
    Q=M*np.sum(mu[sel]*prev[((r[sel]-1)//3)%(M//3)])
    print(f"k={k:2d} L_k-L_(k-1)={L-Lp:.10f}  (2/3)Q_k={2*Q/3:.10f}  Q_k={Q:.6f}")
# (b) where is min of g on units, and the spike growth
for k in (8,10,12,14):
    M=3**k; g=mus[k]*M; u=np.arange(M)%3!=0
    i=np.argmin(np.where(u,g,np.inf)); j=np.argmax(g)
    print(f"k={k}: min g={g[i]:.4f} at r={i} (r-M={i-M}); max g={g[j]:.3f} at r={j} (=-1? {j==M-1}); g(-1)/1.5^k={g[M-1]/1.5**k:.5f}; frac of units with g<0.2: {np.mean(g[u]<0.2):.4f}")
# relative entropy of mu_k w.r.t. Haar (bounded => mu << Haar)
for k in range(2,15,2):
    M=3**k; mu=mus[k]; nz=mu>0
    print(f"k={k} relative entropy sum mu log(3^k mu) = {np.sum(mu[nz]*np.log(M*mu[nz])):.6f}")
