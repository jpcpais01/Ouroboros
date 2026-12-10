# Growth points (renormalization R(r)=T^{L(r)} r, L(r)=bitlength): r is a growth point iff R(r) >= 2^{L(r)}
# (equivalently, by the ceiling, 3^m > 2^L is necessary). Every divergent orbit visits infinitely many.
# (1) exact count of growth points in [2^{L-1},2^L) vs the binomial/entropy prediction 2^{(1-eta)L};
# (2) fatness of growth points: max_{r in E cap [Y,2Y)} Y d(B(r)) vs max over all r, from craftsman anc output.
import numpy as np, math, sys
K=int(sys.argv[1]); LZ=int(sys.argv[2]); N=2.0**K
c=np.fromfile(f"/tmp/cr/anc_c_{K}_{LZ}.bin",dtype=np.uint32).astype(np.float64); d=c/N
Z=1<<LZ
def T(x): return (3*x+1)>>1 if x&1 else x>>1
# vectorized: iterate L steps for all r in a window
eta=1-(lambda t: -(t*math.log2(t)+(1-t)*math.log2(1-t)))(math.log(2)/math.log(3))
print(f"eta=1-H(log_3 2)={eta:.6f}")
print("L  #growth in [2^(L-1),2^L)  frac  log2(#)/L  pred-frac sum_{m:3^m>2^L} C(L-1,m)/2^(L-1)-ish  | max Y*d growth, max Y*d all, argmax growth")
for L in range(4,LZ+1):
    lo,hi=1<<(L-1),1<<L
    x=np.arange(lo,hi,dtype=np.int64); m=np.zeros_like(x)
    for _ in range(L):
        o=x&1; m+=o; x=np.where(o==1,(3*x+1)>>1,x>>1)
    g=(x>=hi)
    ng=int(g.sum())
    # prediction: words of first L-1 bits uniform; need 3^m>2^L roughly: m> L*log_3 2
    th=L*math.log(2)/math.log(3)
    pred=sum(math.comb(L,k) for k in range(L+1) if k>th)/2**L
    r=np.arange(lo,hi); Y=lo
    mg=(Y*d[r][g]).max() if (ng and hi<=Z) else float('nan'); ma=(Y*d[r]).max() if hi<=Z else float('nan')
    am=r[g][np.argmax(d[r][g])] if (ng and hi<=Z) else -1
    print(f"{L:2d} {ng:9d} {ng/lo:.5f} {math.log2(max(ng,1))/L:.4f} {pred:.5f} | {mg:9.3f} {ma:9.3f} {am}")
