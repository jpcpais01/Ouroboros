import numpy as np, sys
for f in ["heretic_idea_basins_X2e7.out","heretic_idea_basins_X2e8.out"]:
    d=np.loadtxt(f); y=d[:,0].astype(np.int64); c=d[:,1]; k=d[:,2]
    print("==",f)
    for lo,hi in [(1000,2000),(10000,20000),(50000,100000)]:
        m=(y>=lo)&(y<hi)
        for r in [1,2]:
            s=m&(y%3==r)
            print(f" y in [{lo},{hi}) y=={r} mod 3: mean kappa={k[s].mean():.4f}  median={np.median(k[s]):.4f}  min={k[s].min():.4f}  frac(kappa==0)={np.mean(c[s]==0):.4f}  frac(kappa<0.05)={np.mean(k[s]<0.05):.4f}")
        s=m&(y%3==0); print(f"   y==0 mod 3: max count={c[s].max():.0f}")
    m=(y>=50000)&(y<100000)&(y%3!=0)
    print(" mean kappa by y mod 9 :",{r:round(k[m&(y%9==r)].mean(),4) for r in range(9) if r%3})
    print(" mean kappa by y mod 27:",{r:round(k[m&(y%27==r)].mean(),3) for r in range(27) if r%3})
# stability of individual kappa(y) between X=2e7 and 2e8
a=np.loadtxt("heretic_idea_basins_X2e7.out"); b=np.loadtxt("heretic_idea_basins_X2e8.out")
y=a[:,0]; m=(y>=1000)&(y<=3000)&(y%3!=0)
print("corr kappa(2e7) vs kappa(2e8), y in [1e3,3e3]:",np.corrcoef(a[m,2],b[m,2])[0,1], " mean |diff|:",np.mean(abs(a[m,2]-b[m,2])))
