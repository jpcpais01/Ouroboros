# HERETIC: verify PSLQ-found relations for S_5, S_6 at 110 digits (residuals)
from mpmath import mp, mpf, pi, zeta, clsin, quad, log, sin, nstr
mp.dps = 110
def S(k):
    s = mpf(0); t = mpf(1)/2; n = 1
    while True:
        term = t / mpf(n)**k; s += term
        if abs(term) < mpf(10)**(-mp.dps-5): break
        t = t*(n+1)/(2*(2*n+1)); n += 1
    return s
Ls5 = -quad(lambda t: log(2*sin(t/2))**4, [0, pi/6, pi/3])
r5 = S(5) - (2*pi*clsin(4,pi/3) + pi**2*zeta(3)/9 - mpf(19)/3*zeta(5))
r6 = S(6) - (-mpf(2029)/136080*pi**6 - mpf(4)/3*zeta(3)**2 - mpf(2)/9*pi*Ls5)
r3 = S(3) - (mpf(2)/3*pi*clsin(2,pi/3) - mpf(4)/3*zeta(3))
print("S3 residual", nstr(r3,5)); print("S5 residual", nstr(r5,5)); print("S6 residual", nstr(r6,5))
