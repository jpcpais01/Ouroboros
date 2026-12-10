# Analysis of craftsman_T01x_ancestor.c output: F(M)=max{d(B(z)): m(z)>=M, z<Z}, d=c/N.
import numpy as np, sys
K=int(sys.argv[1]); LZ=int(sys.argv[2]); N=2.0**K; Z=1<<LZ
c=np.fromfile(f"/tmp/cr/anc_c_{K}_{LZ}.bin",dtype=np.uint32).astype(np.float64)
m=np.fromfile(f"/tmp/cr/anc_m_{K}_{LZ}.bin",dtype=np.uint32).astype(np.int64)
m3=np.fromfile(f"/tmp/cr/anc_m3_{K}_{LZ}.bin",dtype=np.uint32).astype(np.int64)
d=c/N; z=np.arange(Z)
ok=(z>=2)&(m>0)
print(f"N=2^{K}, z<2^{LZ}; checks: d(7)={d[7]:.5f} d(4616)={d[4616]:.5f} m(4616)={m[4616]} m(9232)={m[9232]}")
# sort by m descending, running max of d
idx=np.where(ok)[0]; order=idx[np.argsort(-m[idx],kind='stable')]
runmax=np.maximum.accumulate(d[order]); 
print("\n(A) F(M)=max{d(B(z)): m(z)>=M, z<Z}.  Columns: M, F(M), M*F(M), M*F/log2 M, argmax z, m(z), m3(z)")
ms=m[order]
for j4 in range(4,4*LZ-7):
    M=2**(j4/4); 
    k=np.searchsorted(-ms,-M,side='right')-1   # last index with m>=M
    if k<0: continue
    am=np.argmax(d[order[:k+1]]); zz=order[am]
    F=d[zz]
    if j4%2==0: print(f"M=2^{j4/4:5.2f}={M:10.1f}  F={F:.3e}  M*F={M*F:8.3f}  MF/log2M={M*F/np.log2(M):6.3f}  z={zz} m={m[zz]} m3={m3[zz]}")
# (B) distribution of d*m binned by m
print("\n(B) by dyadic bins of m(z) (z<Z, 3!|z, d>0): max d*m, quantiles of d*m, count; argmax")
for j in range(1,LZ):
    sel=ok&(m>=2**j)&(m<2**(j+1))&(z%3!=0)&(d>0)
    if sel.sum()==0: continue
    v=d[sel]*m[sel]; i=np.argmax(v); zz=z[sel][i]
    print(f"m in [2^{j},2^{j+1}): n={sel.sum():8d} max d*m={v.max():8.3f} (z={zz},m={m[zz]},d={d[zz]:.3e})  q50={np.quantile(v,.5):.3f} q99={np.quantile(v,.99):.3f} q9999={np.quantile(v,.9999):.3f}")
# (C) same with the Visionary's m3
print("\n(C) by bins of m3(z) (min over 3!|n in B(z)): max d*m3")
for j in range(1,LZ):
    sel=ok&(m3>=2**j)&(m3<2**(j+1))&(z%3!=0)&(d>0)
    if sel.sum()==0: continue
    v=d[sel]*m3[sel]; i=np.argmax(v); zz=z[sel][i]
    print(f"m3 in [2^{j},2^{j+1}): max d*m3={v.max():8.3f} (z={zz}, m3={m3[zz]}, m={m[zz]})")
# (D) fraction of z which are their own minimum
own=ok&(m==z); print("\n(D) fraction of z<Z with m(z)=z:",own.sum()/ok.sum())
np.save(f"/tmp/cr/anc_dm_{K}_{LZ}.npy",np.stack([z[ok],m[ok],c[ok]]))
