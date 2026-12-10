# ARCHITECT T010: lower bound f_n(x) >= prod 3/2^{a_i} = (x/y) prod (1+1/(3y_i))^{-1}
# along a forward Syracuse path y -> x (n steps), versus x^theta. Exact rationals.
from fractions import Fraction
import math
def syr(n):
    m=3*n+1; a=0
    while m%2==0: m//=2; a+=1
    return m,a
for y in [27,41,1980976057694848447]:
    n=y; best=None; p=Fraction(1); k=0
    while n!=1:
        m,a=syr(n); p*=Fraction(3,2**a); k+=1; n=m
        if best is None or n>best[0]: best=(n,k,p)
    x,k,p=best
    # identity check: prod 3/2^a == (x/y)*prod(3y_i/(3y_i+1)) over y_i = y,...,S^{k-1}y
    q=Fraction(x,y); n=y
    for _ in range(k): q*=Fraction(3*n,3*n+1); n,_a=syr(n)
    print(f"y={y} oddmax x={x} n={k} identity_ok={p==q} log10 f_n(x)>= {math.log10(p):.3f} "
          f"theta_needed>= {math.log(float(p))/math.log(x):.4f}")
