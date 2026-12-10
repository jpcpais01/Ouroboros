"""SKEPTIC T027: is the named hypothesis QEquidist plausible? Exact QA(p,k1,k2) as defined in
lean/Ouroboros/NoThreeInLine/TheoremH.lean (pairs (a,b) in H_k1 x H_k2 with a.1+a.2=b.1+b.2, grid {0..p-2}^2,
H_k: (x+1)(y+1)=k mod p), for ALL pairs k1!=k2 (matrix product of anti-diagonal histograms).
Reports min_{k1!=k2} QA/p and the worst pair, and the max of (2/3 p - QA)/sqrt(p)."""
import numpy as np, sympy
def stats(p):
    X=np.arange(1,p)                       # X = x+1
    inv=np.array([pow(int(x),p-2,p) for x in X])
    H=np.zeros((p,2*p),dtype=np.int64)     # H[k, s] = #{X : X + (k/X mod p) = s}
    for k in range(1,p):
        Y=(k*inv)%p
        np.add.at(H[k], X+Y, 1)
    Q=H[1:,:]@H[1:,:].T                    # Q[k1-1,k2-1]
    np.fill_diagonal(Q, 10**9)
    i,j=np.unravel_index(np.argmin(Q),Q.shape)
    qmin=Q[i,j]
    return qmin, (i+1,j+1)
print(" p   min QA/p  worst(k1,k2)  (2p/3-minQA)/sqrt(p)")
for p in [101,211,401,809,1201,1601,2003,3001]:
    p=sympy.nextprime(p-1)
    q,w=stats(p)
    print(f"{p:5d} {q/p:8.4f}  {w}  {(2*p/3-q)/p**0.5:6.2f}",flush=True)
