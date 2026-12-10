# VISIONARY T014: the lower-tail ratio  rho(n) = -ln P(T=0) / E[T]  for the uniform 2-regular model, exactly.
#  P(T=0) = Z(n)/M(n)  (Z = A000755, M = A001499),
#  E[T]  = r(n) N_3(n), with r(n) = D(n) / (C(n,3)^2 * 6),  D(n) = C(2n,3) - 2n(2n-2) + 2n
#  (row- and column-permutation invariance: every cell triple in distinct rows and columns is equally likely;
#   D(n) = number of point triples of S in distinct rows and columns, the same for every 2-regular S).
# Guy-Kelly (Poisson) says rho -> 1.  Conjecture V1 (lower-tail Poisson law) says liminf rho >= 1.
import math
from math import comb, factorial, gcd
Z=[0,1,2,11,32,50,132,380,368,1135,1120,4348,3622,10568,30634,46304,55576,152210,258176,941580]  # A000755, n=1..20
def M2(n): return sum((-1)**k*factorial(n)**2*factorial(2*n-2*k)//(factorial(k)*factorial(n-k)**2*2**(2*n-k)) for k in range(n+1))
def N3(n): return 2*sum((gcd(a,b)-1)*(n-a)*(n-b) for a in range(1,n) for b in range(1,n))
print(" n    ln M      -lnP     E[T]    rho=-lnP/E[T]   (-lnP-E[T])/n   E[T]/lnM")
for n in range(4,21):
    D=comb(2*n,3)-2*n*(2*n-2)+2*n; r=D/(comb(n,3)**2*6); ET=r*N3(n); M=M2(n); lp=math.log(M/Z[n-1])
    print(f"{n:2d}  {math.log(M):7.2f}  {lp:7.2f}  {ET:7.2f}     {lp/ET:.3f}          {(lp-ET)/n:+.3f}        {ET/math.log(M):.3f}")
