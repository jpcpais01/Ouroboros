# VISIONARY T014: the gcd potential Phi(S)=sum_{pairs p<q in S}(gcd(q-p)-1) (= number of interior
# lattice points over all pairs, axis pairs included, gcd(k,0)=k), against the PROVEN marginal floor
#   Phi(S) = sum_{g>=2} phi(g) C_g(S),  C_g(S)=#{pairs p=q mod g} >= F_g(2n) (convexity over g^2 classes)
# usage: python3 visionary_T014_phi.py n [nrand] [solutions.npy]
import sys, math, numpy as np
from sympy import totient
here=__file__.rsplit('/',1)[0]
n=int(sys.argv[1]); NR=int(sys.argv[2]) if len(sys.argv)>2 else 2000
rng=np.random.default_rng(11)
def F(g,m):  # min sum C(c,2) for m balls in g^2 boxes
    a,b=divmod(m,g*g); return b*(a+1)*a//2+(g*g-b)*a*(a-1)//2
floor=sum(int(totient(g))*F(g,2*n) for g in range(2,n))
floor_small=floor  # all of it comes from g<=sqrt(2n)
def phi_split(S):
    S=np.asarray(S); d=S[:,None,:]-S[None,:,:]
    G=np.gcd(np.abs(d[...,0]),np.abs(d[...,1]))
    iu=np.triu_indices(len(S),1); G=G[iu]
    tot=(G-1).sum()
    # part from moduli g<=sqrt(2n): sum over pairs of sum_{g|G, 2<=g<=sqrt(2n)} phi(g)
    Q=int(math.isqrt(2*n))
    small=sum(int(totient(g))*int((G%g==0).sum()) for g in range(2,Q+1))
    return tot, small
def rand2reg():
    while True:
        cols=rng.permutation(np.repeat(np.arange(n),2)); rows=np.repeat(np.arange(n),2)
        cells=set(zip(cols.tolist(),rows.tolist()))
        if len(cells)==2*n: return list(cells)
if len(sys.argv)>3: sols=np.load(sys.argv[3]); tag='SAT'
else: sols=np.fromfile(f"{here}/visionary_T014_vsol_{n}.bin",dtype=np.uint8).reshape(-1,2*n,2).astype(int); tag='all'
A=np.array([phi_split(S) for S in sols]); R=np.array([phi_split(rand2reg()) for _ in range(NR)])
print(f"n={n} ({tag} {len(sols)} sols, {NR} random)  floor={floor}  floor/n^2ln n={floor/(n*n*math.log(n)):.3f}")
print(f"  Phi: sol {A[:,0].mean():.1f} [min {A[:,0].min()}]  rand {R[:,0].mean():.1f}+-{R[:,0].std():.1f}   sol/rand={A[:,0].mean()/R[:,0].mean():.3f}  floor/rand={floor/R[:,0].mean():.3f}")
print(f"  small-moduli part (g<=sqrt 2n): sol {A[:,1].mean():.1f}  rand {R[:,1].mean():.1f}  floor {floor}")
print(f"  large-moduli part:              sol {(A[:,0]-A[:,1]).mean():.1f}  rand {(R[:,0]-R[:,1]).mean():.1f}  (ratio {(A[:,0]-A[:,1]).mean()/(R[:,0]-R[:,1]).mean():.3f})")
