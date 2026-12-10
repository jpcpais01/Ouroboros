# VISIONARY T014: universal (all 2-regular S) lower bounds for the Lin and Quad terms of
#   T(1_S) = E + Lin + Quad + Cub   (see visionary_T014_taylor.py)
# Lin >= Lin_min = u^2 * min_{2-regular S} sum_{g in S} c(g) - 3E   (transportation LP, integral)
# Quad = (u/2) f^T W f >= (u/2) lambda_min(W on {zero row & column sums}) * ||f||^2,  ||f||^2 = 2n-4
# If 2|lambda_min| ~ E, the pair term alone can cancel the whole first moment "spectrally".
import sys, math, numpy as np
from scipy.optimize import linprog
from scipy.linalg import eigh
for n in map(int, sys.argv[1:]):
    N=n*n; u=2/n; idx=lambda x,y:x*n+y
    W=np.zeros((N,N)); c=np.zeros(N); ntri=0
    for a in range(1,n):
        for b in range(-(n-1),n):
            if b==0 or math.gcd(a,b)!=1: continue
            for x in range(n):
                for y in range(n):
                    if 0<=x-a<n and 0<=y-b<n: continue
                    L=[]; X,Y=x,y
                    while 0<=X<n and 0<=Y<n: L.append(idx(X,Y)); X+=a; Y+=b
                    k=len(L)
                    if k>=2:
                        for i in range(k):
                            for j in range(i+1,k): W[L[i],L[j]]=W[L[j],L[i]]=k-2
                    if k>=3:
                        ntri+=k*(k-1)*(k-2)//6
                        for p in L: c[p]+=(k-1)*(k-2)//2
    E=ntri*u**3
    # zero-marginal projector
    R=np.kron(np.eye(n),np.ones((n,n))/n); C=np.kron(np.ones((n,n))/n,np.eye(n)); J=np.ones((N,N))/N
    P=np.eye(N)-R-C+J
    lam=eigh(P@W@P,eigvals_only=True)
    lmin=lam[0]
    # Lin_min: min sum c(g) x_g, 0<=x<=1, row & col sums 2 (totally unimodular -> integral)
    A=np.zeros((2*n,N)); 
    for x in range(n):
        for y in range(n): A[x,idx(x,y)]=1; A[n+y,idx(x,y)]=1
    res=linprog(c,A_eq=A,b_eq=2*np.ones(2*n),bounds=(0,1),method='highs')
    Linmin=u*u*res.fun-3*E
    print(f"n={n}: E={E:.2f}  Lin_min/E={Linmin/E:+.3f}  Quad_spectral_min/E={(u/2)*lmin*(2*n-4)/E:+.3f}  (lambda_min={lmin:.2f}, lambda_max={lam[-1]:.2f})",flush=True)
