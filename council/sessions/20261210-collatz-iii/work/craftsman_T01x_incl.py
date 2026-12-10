# Check of the barrier inclusion  B(z) ⊆ P_Y(eps_Y(z))  whenever m(z)>=2Y  (exact, finite N=2^31):
#   c(z)=#{n<N: z in O(n)}  <=  E_{Y,N}(eps_Y(z)),  Y=2^(floor(log2 m(z))-1), eps_Y(z)=first orbit value of z below 2Y.
# And tightness ratio c(z)/E(eps) for the fattest trees per m-bin.
import numpy as np
K=31; N=2.0**K
c=np.fromfile(f"/tmp/cr/anc_c_{K}_22.bin",dtype=np.uint32).astype(np.int64)
m=np.fromfile(f"/tmp/cr/anc_m_{K}_22.bin",dtype=np.uint32).astype(np.int64)
E=np.fromfile(f"/tmp/cr/entry_{K}_25.bin",dtype=np.uint32).astype(np.int64)
Z=len(c); z=np.arange(Z)
sel=np.where((z>=8)&(m>=4))[0]
# vectorised orbit to first value below 2Y
Y=2**(np.floor(np.log2(m[sel])).astype(np.int64)-1); x=sel.copy(); act=np.ones(len(x),bool)
for it in range(2000):
    act=x>=2*Y
    if not act.any(): break
    xa=x[act]; x[act]=np.where(xa&1,(3*xa+1)//2,xa//2)
eps=x; Ee=E[eps]; cz=c[sel]
viol=(cz>Ee).sum()
print(f"inclusion check over {len(sel)} trees z<2^22 (m(z)>=4): violations of c(z)<=E_Y(eps_Y(z)) = {viol}")
print(f"entry points all in [Y,2Y): {np.all((eps>=Y)&(eps<2*Y))}")
r=cz/Ee
print("ratio c/E quantiles:",np.quantile(r,[.5,.9,.99,1]).round(4))
print("\nfattest tree per m-bin: z, m, d*m, Y, eps, Y*e_Y(eps), ratio d/e")
for j in range(3,22):
    s=(m[sel]>=2**j)&(m[sel]<2**(j+1))&(z[sel]%3!=0)
    if not s.any(): continue
    dm=cz[s]/N*m[sel][s]; i=np.argmax(dm)
    print(f"2^{j:2d}: z={sel[s][i]:8d} m={m[sel][s][i]:8d} d*m={dm[i]:6.2f} Y=2^{int(np.log2(Y[s][i]))} eps={eps[s][i]:8d} Ye={Y[s][i]*Ee[s][i]/N:6.2f} ratio={r[s][i]:.3f}")
