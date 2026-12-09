# VISIONARY T002: higher-precision PSLQ for S_5 (and a depth-1 attempt on S_6)
from mpmath import mp, mpf, pi, zeta, clsin, pslq, log
mp.dps = 120
def S(k):
    s = mpf(0); n = 1; t = mpf(1)/2
    while True:
        term = t / mpf(n)**k; s += term
        if abs(term) < mpf(10)**(-mp.dps-5): break
        t = t*(n+1)/(2*(2*n+1)); n += 1
    return s
S5, S6 = S(5), S(6)
cand = 2*pi*clsin(4, pi/3) + pi**2*zeta(3)/9 - mpf(19)/3*zeta(5)
print("S5 - [2 pi Cl4(pi/3) + pi^2 zeta3/9 - 19/3 zeta5] =", mp.nstr(S5 - cand, 5))
# corrected weight-6 depth-1 basis (odd-index clsin at pi/3 are Bernoulli polynomials -> trivial)
C2, C4 = clsin(2, pi/3), clsin(4, pi/3)
b6 = [S6, pi**6, zeta(3)**2, pi*zeta(3)*C2, pi**2*C2**2, C2*C4, pi*zeta(5)]
print("S6 PSLQ (depth-1 products):", pslq(b6, maxcoeff=10**7, maxsteps=10**7))
