# Stationary measure mu of the random walk x -> x/2, (dx+1)/2 (prob 1/2 each) on Z_d (d=3,5,7),
# computed exactly level by level: mu_k(r) = 1/2 mu_k(r/2) + 1/2 * [push of mu_{k-1} by x->(dx+1)/2]
# Equivalent (transfer form): mu_k(r) = 1/2 mu_k(2r) ... careful: we solve mu = 1/2 f0_* mu + 1/2 f1_* mu.
# f0_* mu (r) = mu(f0^{-1} r) = mu(2r);  f1_* mu (r) = [r = 1/2 mod d] mu_{k-1}((2r-1)/d mod d^{k-1}).
import numpy as np, sys
def stationary(d, K):
    mus=[np.array([1.0])]
    for k in range(1,K+1):
        M=d**k; r=np.arange(M)
        inv2=pow(2,-1,M)
        prev=mus[-1]
        b=np.zeros(M)
        mask=((2*r-1)%d==0)
        b[mask]=0.5*prev[((2*r[mask]-1)//d)%(d**(k-1))]
        # mu(r) = 1/2 mu(2r) + b(r): iterate along doubling cycles; solve by fixed-point via repeated squaring
        # mu = sum_j 2^-j b(2^j r): truncate at 80 terms (2^-80)
        mu=np.zeros(M); idx=r.copy(); w=1.0
        for j in range(90):
            mu+=w*b[idx]; idx=(2*idx)%M; w*=0.5
        mus.append(mu)
    return mus
if __name__=="__main__":
    for d,K in [(3,14),(5,9),(7,7)]:
        mus=stationary(d,K)
        print(f"d={d}: dimension heuristic 2log2/log d = {2*np.log(2)/np.log(d):.4f}")
        for k in range(1,K+1):
            mu=mus[k]; M=d**k; g=mu*M
            units=(np.arange(M)%d!=0)
            L2=np.sum(mu**2)*M
            print(f"  k={k:2d} sum={mu.sum():.12f} L2norm^2*d^k={L2:10.5f}  max g={g.max():9.4f} min g on units={g[units].min():.3e}  mass on 0 mod d={mu[~units].sum():.2e}")
    mus=stationary(3,3)
    for k in (1,2,3):
        print(k, np.round(mus[k]*3**k,6))
