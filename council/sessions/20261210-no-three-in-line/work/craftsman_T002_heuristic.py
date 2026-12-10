# CRAFTSMAN T002: compare exact counts T(n) (A000755, n<=20; n<=10 re-checked by craftsman_T002_count.c)
# with the Guy-Kelly-type Poisson heuristic  T(n) ~ M(n) exp(-E(n)),
#  M(n) = # n x n 0/1 matrices with all row/col sums 2 (A001499), computed by DP,
#  E(n) = (2/n)^3 * N3(n),  N3(n) = # collinear triples of grid points not on a row/column
#       = 2 * sum_{1<=a,b<=n-1} (gcd(a,b)-1)(n-a)(n-b)   (span vector (a,b), gcd-1 middle points).
from math import gcd, log, lgamma, pi
from functools import lru_cache
T = [0,1,2,11,32,50,132,380,368,1135,1120,4348,3622,10568,30634,46304,55576,152210,258176,941580]
def M(n):
    # columns state: (c2 = #cols needing 2, c1 = #cols needing 1); fill rows one at a time
    from collections import defaultdict
    st = {(n,0):1}
    for _ in range(n):
        nx = defaultdict(int)
        for (c2,c1),w in st.items():
            # choose 2 columns: both from c2, both from c1, one each
            if c2>=2: nx[(c2-2,c1+2)] += w*c2*(c2-1)//2
            if c1>=2: nx[(c2,c1-2)] += w*c1*(c1-1)//2
            if c2>=1 and c1>=1: nx[(c2-1,c1)] += w*c2*c1
        st = nx
    return st.get((0,0),0)
def N3(n):
    return 2*sum((gcd(a,b)-1)*(n-a)*(n-b) for a in range(1,n) for b in range(1,n))
print(" n      T(n)        M(n)     -ln(T/M)    E(n)    ratio   (-ln(T/M))/(n ln n)  E/(n ln n)")
for n in range(3,21):
    t=T[n-1]; m=M(n); L=-log(t/m); E=(2/n)**3*N3(n)
    print(f"{n:2d} {t:9d} {m:12.4e} {L:9.3f} {E:9.3f} {L/E:7.3f} {L/(n*log(n)):9.4f} {E/(n*log(n)):9.4f}")
# asymptotics of E/(n ln n)
for n in [50,100,200,400,800]:
    E=(2/n)**3*N3(n); print(n, E/(n*log(n)), "lnM/(n ln n)=", log(M(n))/(n*log(n)) )
