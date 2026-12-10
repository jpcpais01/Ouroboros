import numpy as np
b=np.loadtxt("heretic_idea_basins_X2e8.out"); y=b[:,0].astype(np.int64); k=b[:,2]
for e in range(6,17):
    m=(y>=2**e)&(y<2**(e+1))&(y%3!=0)
    i=np.argmin(k[m]); ym=y[m][i]
    print(f"y in [2^{e},2^{e+1}): n={m.sum():6d}  min kappa={k[m][i]:.4f} at y={ym} (y mod 81={ym%81}, base3={np.base_repr(ym,3)[-6:]})  1%-quantile={np.quantile(k[m],0.01):.3f} max={k[m].max():.1f}")
