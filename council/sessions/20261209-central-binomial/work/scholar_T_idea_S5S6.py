from mpmath import mp, nsum, binomial, pi, zeta, clsin, pslq, inf, sqrt
mp.dps = 90
a = pi/3
def S(k): return nsum(lambda n: 1/(n**k*binomial(2*n,n)), [1, inf])
s5, s6 = S(5), S(6)
r5 = pslq([s5, zeta(5), pi**2*zeta(3), pi*clsin(4,a), pi**3*clsin(2,a)], maxcoeff=10**6, maxsteps=10**7)
print("S5", r5, "check", mp.nstr(s5 - (2*pi*clsin(4,a) + pi**2*zeta(3)/9 - 19*zeta(5)/3), 5))
print("S6 vs pi^6", pslq([s6, pi**6], maxcoeff=10**8, maxsteps=10**7))
print("S6 basis", pslq([s6, pi**6, zeta(3)**2, pi*clsin(5,a)*0+pi*clsin(2,a)*zeta(3), clsin(2,a)**2*pi**2, pi*sqrt(3)*zeta(5)], maxcoeff=10**6, maxsteps=10**7))
