# Decompose the sibling min-loss R_k of g_k by 3-adic closeness to -1 (the ladder / negative-cycle spike)
# and to +1, +2 (the positive cycle valley). Input: /tmp/cw/g_k{k}.bin from craftsman_T017_gk.c
import numpy as np, sys
k=int(sys.argv[1]); N=3**k; Nm=3**(k-1)
g=np.fromfile(f"/tmp/cw/g_k{k}.bin",dtype=np.float64)
tri=np.stack([g[0:Nm],g[Nm:2*Nm],g[2*Nm:3*Nm]])   # children of s mod 3^{k-1}: s, s+3^{k-1}, s+2*3^{k-1}
s=np.arange(Nm); unit=(s%3!=0)
av=tri.mean(0); mn=tri.min(0); loss=(av-mn)
tot=av[unit].sum(); print(f"k={k} R_k={loss[unit].sum()/tot:.5f}")
def depth(target):
    # number of low ternary digits of s (mod 3^{k-1}) agreeing with target (mod 3^{k-1})
    d=np.zeros(Nm,dtype=np.int32); t=target%Nm; x=s.copy(); y=np.full(Nm,t)
    alive=np.ones(Nm,bool)
    for i in range(k-1):
        eq=alive&((x%3)==(y%3)); d+=eq; alive=eq; x//=3; y//=3
    return d
for name,t in (("-1 (ladder/spike)",-1),("+1 (positive cycle)",1),("+2 (positive cycle)",2)):
    d=depth(t)
    print(" closeness to",name)
    for v in range(0,k):
        sel=unit&(d==v)
        if sel.sum()==0: continue
        print(f"   depth {v:2d}: Haar share {sel.sum()/unit.sum():.4f}  mass share {av[sel].sum()/tot:.4f}  loss share {loss[sel].sum()/loss[unit].sum():.4f}  rel.loss {loss[sel].sum()/av[sel].sum():.4f}")
# loss vs local size of g: bin triples by av quantile
q=np.quantile(av[unit],[0,.1,.5,.9,.99,1])
print(" loss by mass level of the triple (avg g):")
for a,b in zip(q[:-1],q[1:]):
    sel=unit&(av>=a)&(av<=b)
    print(f"   avg in [{a:.3g},{b:.3g}]: mass share {av[sel].sum()/tot:.3f} rel.loss {loss[sel].sum()/av[sel].sum():.4f} loss share {loss[sel].sum()/loss[unit].sum():.3f}")
