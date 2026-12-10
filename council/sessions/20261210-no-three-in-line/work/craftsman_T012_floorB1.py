# CRAFTSMAN T012: (1) exact mean of I over uniform 2-regular matrices: E[I] = 3 q(n) N_3(n),
#   q(n) = 2(2n-3)/(n(n-1)^2) (row/column-permutation invariance), N_3 = #non-axis collinear cell triples.
# (2) a rigorous marginal-forced lower bound B_1(n) <= I_{h=1}(S) for EVERY 2-regular S (Lagrangian dual of
#   the diagonal second-moment identity  sum d^2 + sum s^2 = 2n(n^2-1)/3,  d=x-y, s=x+y-(n-1)).
import sys, numpy as np
from math import gcd, comb
def N3(n):
    return 2*sum((gcd(a,b)-1)*(n-a)*(n-b) for a in range(1,n) for b in range(1,n))
def EI(n):
    return 3*2*(2*n-3)/(n*(n-1)**2)*N3(n)
def B1(n, grid=60):
    # min over m_d>=0 integer, m_d <= n-|d|, sum m_d = 2n, sum m_d d^2 <= V of sum C(m_d,2)(n-|d|-2)
    # weak duality: for mu>=0, nu:  OPT >= 2n*nu - mu*V + sum_d min_m [C(m,2)(L-2) + mu*m*d^2 - nu*m]
    # The direction with the smaller second moment satisfies sum m_d d^2 <= V = n(n^2-1)/3;
    # the other diagonal direction contributes >= 0.  Also the row/col balance gives sum m_d d = 0 (unused).
    V = n*(n*n-1)/3
    ds = np.arange(-(n-1), n); L = n-np.abs(ds)
    ms = np.arange(0, n+1)
    best = -1e18; arg=None
    for mu in np.linspace(0, 4.0/n, grid):
        cost = (ms[None,:]*(ms[None,:]-1)/2)*(L[:,None]-2) + mu*ms[None,:]*(ds[:,None]**2)
        cost = np.where(ms[None,:] <= L[:,None], cost, 1e18)
        # maximize over nu: g(nu) = 2n nu + sum_d min_m (cost - nu m); concave piecewise linear -> scan breakpoints
        lo, hi = -10.0*n, 10.0*n
        for _ in range(80):
            a = lo+(hi-lo)/3; b = hi-(hi-lo)/3
            ga = 2*n*a - mu*V + (cost - a*ms[None,:]).min(1).sum()
            gb = 2*n*b - mu*V + (cost - b*ms[None,:]).min(1).sum()
            if ga < gb: lo = a
            else: hi = b
        g = 2*n*lo - mu*V + (cost - lo*ms[None,:]).min(1).sum()
        if g > best: best, arg = g, (mu, lo)
    return best, arg
if __name__ == '__main__':
    for n in [8,9,10,11,12,13,16,20,24,32,40,64,100,200]:
        b, (mu, nu) = B1(n)
        print(f"n={n:4d} E_rand[I]={EI(n):12.2f}  E/(n^2 ln n)={EI(n)/(n*n*np.log(n)):.3f}  B1={b:10.2f}  B1/n^2={b/n**2:.4f}")
