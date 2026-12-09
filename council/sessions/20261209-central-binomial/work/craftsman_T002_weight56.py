# CRAFTSMAN T002: confirm S_5 PSLQ relation at 150 digits; probe S_6.
from mpmath import mp, mpf, pi, sqrt, zeta, clsin, pslq, binomial
mp.dps = 160
def S(k):
    s = mpf(0); t = mpf(1)/2; n = 1
    while abs(t) > mpf(10)**(-mp.dps-5):
        s += t; t = t*(mpf(n)/(n+1))**k*(n+1)/(2*(2*n+1)); n += 1
    return s
Cl2, Cl4, Cl6 = clsin(2,pi/3), clsin(4,pi/3), clsin(6,pi/3)
s3, s4, s5, s6 = S(3), S(4), S(5), S(6)
print("S3 resid:", mp.nstr(s3 - (2*pi*Cl2/3 - 4*zeta(3)/3), 5))
print("S4 resid:", mp.nstr(s4 - 17*pi**4/3240, 5))
c5 = 2*pi*Cl4 + pi**2*zeta(3)/9 - 19*zeta(5)/3
print("S5 resid vs 2pi Cl4 + pi^2 z3/9 - 19 z5/3:", mp.nstr(s5 - c5, 5))
# S6 weight-6 basis
b = [s6, pi**6, zeta(3)**2, pi*zeta(3)*Cl2, Cl2*Cl4, pi**3*zeta(3)*0+pi**4*Cl2**2/pi**2, pi*clsin(5,pi/3)*0+pi**2*Cl2**2]
b = [s6, pi**6, zeta(3)**2, pi*zeta(3)*Cl2, pi**2*Cl2**2, Cl2*Cl4]
print("PSLQ S6 classical basis:", pslq(b, maxcoeff=10**8, maxsteps=10**6))
