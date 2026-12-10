# Same as craftsman_idea_compare.py, but removes the finite-X chain bias: every a has the trivial
# sub-branch {2^j a <= X} (density 0 as X->inf, but a*log2(X/a)/X ~ 0.1 here). We subtract, for each a,
# the exact count of m<=X whose orbit reaches a through pure halvings, i.e. floor(log2(X/a)) (incl. m=a).
import numpy as np, sys
sys.path.insert(0,'.')
from craftsman_idea_stationary import stationary
X=5e7
V=np.fromfile('/tmp/visits_5e7.bin',dtype=np.uint32).astype(float)
a=np.arange(len(V)); a1=np.maximum(a,1)
chain=np.floor(np.log2(X/a1))+1
mus=stationary(3,10)
lo,hi=10**5,2*10**6
sel=(a>=lo)&(a<hi)
G=a[sel]*(V[sel]-chain[sel])/X
print("mean over a=0 mod 3 after correction:", G[a[sel]%3==0].mean())
for k in (1,2,4,6,8):
    M=3**k; g=mus[k]*M; r=a[sel]%M
    emp=np.bincount(r,weights=G,minlength=M)/np.bincount(r,minlength=M)
    u=np.arange(M)%3!=0
    C=(emp[u]@g[u])/(g[u]@g[u]); rel=np.abs(emp[u]/(C*g[u])-1)
    print(f"k={k}: C={C:.4f} corr={np.corrcoef(emp[u],g[u])[0,1]:.6f} median|rel dev|={np.median(rel):.4f} max={rel.max():.3f}")
    if k==2: print("  mod 9 emp:",np.round(emp,3)," C*g:",np.round(C*g,3))
