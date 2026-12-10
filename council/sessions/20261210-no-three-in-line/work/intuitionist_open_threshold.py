# Naive first moment for the general 2n problem at larger n:
# E(n) = (2/n)^3 * #{collinear grid triples on non-axis lines},  L(n) = log #{0-1 matrices, row/col sums 2} (A001499).
import math
def a001499_log(N):
    # recurrence in log space via ratios: a(m) = m(m-1)/2 * (2 a(m-1) + (m-1) a(m-2))
    la=[0.0,float('-inf'),0.0]
    for m in range(3,N+1):
        r=(m-1)*math.exp(la[m-2]-la[m-1])
        la.append(math.log(m*(m-1)/2)+la[m-1]+math.log(2+r))
    return la
def triples(n):
    T=0
    for a in range(0,n):
        for b in range(1,n):
            if math.gcd(a,b)!=1: continue
            if a==0: continue  # axis-parallel excluded; count a>=1,b>=1 then double for sign of slope
            tmax=(n-1)//max(a,b)
            # triples P, P+s d, P+t d with 0<s<t<=tmax : for each t there are (t-1) choices of s
            T+=sum((t-1)*(n-t*a)*(n-t*b) for t in range(2,tmax+1))
    return 2*T
la=a001499_log(3000)
for n in (40,60,100,150,200,300,400,600,800,1000):
    E=(2/n)**3*triples(n); print(f'n={n:5d}  logcount={la[n]:10.1f}  E={E:10.1f}  ratio={E/la[n]:.3f}',flush=True)
