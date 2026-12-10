import numpy as np, sys
sys.path.insert(0,'.')
from craftsman_idea_stationary import stationary
X=5e7
V=np.fromfile('/tmp/visits_5e7.bin',dtype=np.uint32).astype(float)
V[1:]-=1  # remove the self-visit m=a (all a<=2e6<X)
mus=stationary(3,10)
a=np.arange(len(V))
for (lo,hi) in [(10**4,10**5),(10**5,2*10**6)]:
  sel=(a>=lo)&(a<hi)
  G=a[sel]*V[sel]/X
  print(f"range [{lo},{hi}): mean a*d(a) over all a = {G.mean():.5f}; over a!=0 mod 3: {G[a[sel]%3!=0].mean():.5f}")
  for k in (1,2,4,6,8):
    M=3**k; g=mus[k]*M
    r=a[sel]%M
    s=np.bincount(r,weights=G,minlength=M); c=np.bincount(r,minlength=M)
    emp=s/np.maximum(c,1)
    u=np.arange(M)%3!=0
    C=(emp[u]@g[u])/(g[u]@g[u])
    rel=np.abs(emp[u]/(C*g[u])-1)
    print(f"  k={k}: fit C={C:.5f}  corr={np.corrcoef(emp[u],g[u])[0,1]:.6f}  median|rel dev|={np.median(rel):.4f}  max={rel.max():.3f}")
  if lo==10**5:
    M=9; g=mus[2]*M; r=a[sel]%M
    s=np.bincount(r,weights=G,minlength=M); c=np.bincount(r,minlength=M)
    print("  mod 9 empirical a*d(a):", np.round(s/np.maximum(c,1),4))
    print("  mod 9 g (Haar density):", np.round(g,4))
# spike at -1: a = 3^j-1 style residues
for k in range(2,11):
    M=3**k; g=mus[k]*M
    sel=(a>=10**4)&(a<2*10**6)&(a%M==M-1)
    if sel.sum()>20: print(f"a=-1 mod 3^{k}: n={sel.sum():6d} emp mean a*d(a)={ (a[sel]*V[sel]/X).mean():8.4f}  g(-1)={g[M-1]:8.4f} ratio={(a[sel]*V[sel]/X).mean()/g[M-1]:.4f}")
