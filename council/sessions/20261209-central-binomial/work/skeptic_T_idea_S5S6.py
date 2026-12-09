# SKEPTIC: is the S5 PSLQ hit real? test residual at 150 digits; then probe S6 with a 'depth-1' basis
from mpmath import mp, mpf, pi, zeta, clsin, pslq
mp.dps = 160
def S(k):
    t = mpf(1)/2; s = mpf(0)
    for n in range(1, 700):
        s += t / mpf(n)**k; t = t*(n+1)/(2*(2*n+1))
    return s
S3, S5, S6 = S(3), S(5), S(6)
r3 = S3 - (2*pi*clsin(2,pi/3) - 4*zeta(3))/3
r5 = S5 - (2*pi*clsin(4,pi/3) - mpf(19)/3*zeta(5) + pi**2*zeta(3)/9)
print("S3 residual at 160 dps:", mp.nstr(r3, 5))
print("S5 residual at 160 dps:", mp.nstr(r5, 5))
C2, C4 = clsin(2,pi/3), clsin(4,pi/3)
b = [S6, pi**6, zeta(3)**2, pi*clsin(5,pi/3) if False else pi*C4*pi, pi**3*C2*pi, zeta(5)*pi*1, C2**2*pi**2, C2*C4]
print("S6 depth-1 pslq:", pslq(b, maxcoeff=10**8, maxsteps=10**7))
