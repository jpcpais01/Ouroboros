# FE test: max_{x in [Y,2Y)} Y e_Y(x), e_Y(x)=E_{Y,N}(x)/N, from craftsman_T01x_entry.c, several N.
import numpy as np
LE=25
runs={K:np.fromfile(f"/tmp/cr/entry_{K}_{LE}.bin",dtype=np.uint32).astype(np.float64) for K in (28,30,31)}
print("Y      | max Y*e (N=2^28) (2^30) (2^31) | argmax(2^31) | sum e | frac{Ye>t}, t=4,8,12,16,20 (N=2^31) | max/log2Y | max/lnY")
for j in range(8,LE):
    Y=2**j; row=[]
    for K in (28,30,31):
        e=runs[K][Y:2*Y]*Y/2.0**K; row.append(e.max())
    e=runs[31][Y:2*Y]*Y/2.0**31
    fr=[(e>t).mean() for t in (4,8,12,16,20)]
    print(f"2^{j:2d} | {row[0]:7.2f} {row[1]:7.2f} {row[2]:7.2f} | {Y+int(e.argmax()):9d} | {e.sum()/Y:.4f} | "+" ".join(f"{f:.1e}" for f in fr)+f" | {row[2]/j:.3f} | {row[2]/np.log(Y):.3f}")
# tail shape at Y=2^20,2^22: fit log P(Ye>t) slope
for j in (16,20,22):
    Y=2**j; e=np.sort(runs[31][Y:2*Y]*Y/2.0**31)[::-1]
    ts=np.arange(2,22,2); P=np.array([(e>t).mean() for t in ts])
    good=P>0; sl=np.polyfit(ts[good&(ts>=4)],np.log(P[good&(ts>=4)]),1)[0]
    print(f"Y=2^{j}: P(Ye>t) t=2..20: "+" ".join(f"{p:.2e}" for p in P)+f"  slope(t>=4)={sl:.3f}; top5: "+" ".join(f"{v:.2f}" for v in e[:5]))
