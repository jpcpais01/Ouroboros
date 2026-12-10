# Analysis of craftsman_T019_twin.c (N=2^30, z,x<2^24): FE and F' on 3x+1, 3x-1, 3x+5 (5!|n).
import numpy as np
K,LZ=30,24; Z=1<<LZ
def load(S,nm): return np.fromfile(f"/tmp/cr/tw{S}_{nm}_{K}_{LZ}.bin",dtype=np.uint32).astype(np.float64)
for S in (1,-1,5):
    c,E,m=load(S,"c"),load(S,"E"),load(S,"m").astype(np.int64)
    z=np.arange(Z); el=(z>0)&((z%5!=0) if S==5 else True)
    Neff=2.0**K*(0.8 if S==5 else 1.0)
    print(f"\n===== 3x{S:+d} =====  (N=2^{K}{', 5!|n' if S==5 else ''})")
    print(" FE: R(x)=E(x)/mean_x E over eligible x in [Y,2Y).   Y | max R | max R/log2 Y | P(R>4) P(R>8) P(R>12) P(R>16) | tail slope(t>=4)")
    for j in range(10,LZ-1):
        Y=2**j; sel=el[Y:2*Y]; e=E[Y:2*Y][sel]; R=e/e.mean()
        ts=np.arange(4,22,2); P=np.array([(R>t).mean() for t in ts]); g=P>0
        sl=np.polyfit(ts[g],np.log(P[g]),1)[0] if g.sum()>2 else np.nan
        print(f"  2^{j:2d} | {R.max():6.2f} | {R.max()/j:5.3f} | {P[0]:.1e} {P[2]:.1e} {P[4]:.1e} {P[6]:.1e} | {sl:6.3f}")
    d=c/Neff; ok=el&(m>0)&(z>=2)&(d>0)
    print(" F': bins of m(z) (z<2^24, 3!|z, z not on a cycle):  max d*m | max d*m/log2 m | q99 of d*m | argmax z (m)")
    noncyc=ok&(z%3!=0)&(m<z)|(ok&(z%3!=0)&(m==z))
    for jj in range(3,LZ):
        s=noncyc&(m>=2**jj)&(m<2**(jj+1))
        if s.sum()<10: continue
        v=d[s]*m[s]; i=np.argmax(v); zz=z[s][i]
        print(f"  m in [2^{jj:2d},2^{jj+1:2d}) n={s.sum():8d} | {v.max():7.3f} | {v.max()/np.log2(m[zz]):6.3f} | {np.quantile(v,.99):6.3f} | {zz} ({m[zz]})")
