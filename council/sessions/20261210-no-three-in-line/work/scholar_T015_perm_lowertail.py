# SCHOLAR T015: lower-tail ratio rho = -ln P(T=0) / E[T] for UNIFORM RANDOM PERMUTATIONS
# (one point per row and column), using OEIS A179040 (Hardin et al.; permutations with no 3 collinear).
# E[T] is exact: every cell triple in distinct rows and columns is present with prob 1/(n(n-1)(n-2)).
from math import gcd, lgamma, log
A179040 = [1,1,2,4,18,56,272,1000,6080,33644,214024,1363836,10877964,75783376,
           648644300,5765475224,49406530846,431491536076]
def n3_distinct(n):
    # collinear cell triples with pairwise distinct x and distinct y (non-axis lines)
    # count via primitive directions (a,b), a>=1, b!=0: for each line count points L, add C(L,3)
    tot = 0
    for a in range(1, n):
        for b in range(-(n-1), n):
            if b == 0 or gcd(a, abs(b)) != 1: continue
            # number of AP-triples (p, p+i v, p+j v) generalized: count triples on lines of direction (a,b)
            # = sum over lines C(L,3) = sum over pairs of steps; do it by counting k-step chains:
            # triples are {p+i v, p+j v, p+k v}; count = sum_{d1,d2>=1} #(p with p+(d1+d2)v in grid)
            for s in range(2, n):  # s = total span in steps
                if a*s > n-1 or abs(b)*s > n-1: break
                cnt_p = (n - a*s) * (n - abs(b)*s)
                tot += cnt_p * (s-1)   # choices of middle point
    return tot
print(" n   E[T]_perm   -lnP(T=0)   rho     (-lnP-E)/n")
for n in range(3, len(A179040)):
    N3 = n3_distinct(n)
    ET = N3 / (n*(n-1)*(n-2))
    lnP = log(A179040[n]) - lgamma(n+1)
    print(f"{n:2d} {ET:10.4f} {(-lnP):11.4f} {(-lnP)/ET:7.4f} {(-lnP-ET)/n:8.4f}")

# Cross-check of VISIONARY T014's 2-regular rho at small n (A001499 = # 2-regular n x n 0/1 matrices,
# A000755 = # no-three-in-line 2n-sets), recomputing A001499 by the standard recurrence.
from math import comb
def a001499(N):
    a=[1,0,1]
    for n in range(3,N+1):
        # a(n) = n(n-1)/2 * (2 a(n-1) + (n-1) a(n-2))
        a.append(n*(n-1)//2*(2*a[n-1]+(n-1)*a[n-2]))
    return a
A1499=a001499(20)
A755={4:11,5:32,6:50,7:132,8:380,9:368,10:1135,11:1120,12:4348}
print("\n2-regular cross-check:\n n   E[T]_2reg  -lnP(T=0)  rho")
for n,z in A755.items():
    npairs_tr = comb(2*n,3) - 2*n*(2*n-2) + 2*n   # point triples of S in distinct rows & cols
    cell_tr = (n*(n-1)*(n-2))**2 // 6             # cell triples in distinct rows & cols
    ET = n3_distinct(n) * npairs_tr / cell_tr
    lnP = log(z) - log(A1499[n])
    print(f"{n:2d} {ET:10.4f} {-lnP:10.4f} {-lnP/ET:7.4f}")
