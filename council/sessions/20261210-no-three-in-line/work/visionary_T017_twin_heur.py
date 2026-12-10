# VISIONARY T017: Guy-Kelly-type ledger for the q=2 function-field twin vs the integer grid.
from math import comb, log
def lnM(n):
    a=[1,0]
    for m in range(2,n+1): a.append(m*(m-1)//2*(2*a[m-1]+(m-1)*a[m-2]))
    return log(a[n])
for k in range(3,9):
    n=2**k
    # q=2 twin: directions of degree e: 3 (e=0; rows, cols exact => only the diagonal class counts), 6*4^(e-1) (e>=1)
    ET=0.0
    for e in range(0,k-1):
        L=2**(k-e); D=1 if e==0 else 6*4**(e-1)
        ET+=D*(n*n//L)*comb(L,3)*(2/n)**3
    print(f"twin q=2 k={k} n={n}: E T(product approx)={ET:8.1f}  lnM={lnM(n):8.1f}  lnM-ET={lnM(n)-ET:8.1f}  lnM-1.1ET={lnM(n)-1.1*ET:8.1f}")
print("q=3 twin (directions of degree e: 4 for e=0 [2 of them rows/cols, exact], 24*9^(e-1) for e>=1)")
for k in range(2,6):
    n=3**k; ET=0.0
    for e in range(0,k):
        L=3**(k-e); D=2 if e==0 else 24*9**(e-1)
        if L>=3: ET+=D*(n*n//L)*comb(L,3)*(2/n)**3
    print(f"twin q=3 k={k} n={n}: E T={ET:8.1f}  lnM={lnM(n):8.1f}  lnM-1.1ET={lnM(n)-1.1*ET:8.1f}")
