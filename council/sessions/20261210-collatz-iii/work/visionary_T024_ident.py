# exact check of the renewal identity Phi_j(2^r) = E[ e(c_r/3^j) * phi(j-K_r) ],  K_r ~ #ones in r fair coins,
# c_r = sum_{k<=K} 3^{k-1} 2^{r-A_k},  phi(m)=Phi_m(1) (=1 for m<=0).  Enumerate all 2^r coin prefixes.
import numpy as np, itertools, cmath, math
phis={}
for j in (8,9,10):
    pass
def dp(J,AMAX=64):
    Phi=np.ones(1,dtype=np.complex128); out={0:Phi}
    for j in range(1,J+1):
        q=3**j; xi=np.arange(q,dtype=np.int64); inv2=pow(2,-1,q); cur=xi.copy(); o=np.zeros(q,dtype=np.complex128); w=1.0
        for a in range(1,AMAX+1):
            cur=(cur*inv2)%q; w*=0.5; o+=w*np.exp(2j*np.pi*cur/q)*Phi[cur%(q//3)]
        Phi=o; out[j]=Phi
    return out
D=dp(10)
phi=lambda m: 1.0 if m<=0 else D[m][1]
worst=0
for j in (6,8,10):
    q=3**j
    for r in range(0, 17):
        tot=0j
        for bits in range(1<<r):
            # positions (1-based) of ones among first r flips
            K=0; c=0
            for p in range(1,r+1):
                if (bits>>(p-1))&1:
                    K+=1; c+=3**(K-1)*2**(r-p)
            tot+= cmath.exp(2j*math.pi*(c%q)/q)*phi(j-K)
        tot/= (1<<r)
        lhs=D[j][pow(2,r,q)]
        worst=max(worst,abs(lhs-tot))
    print("j",j,"max |LHS-RHS| over r<=16:",worst,flush=True)
