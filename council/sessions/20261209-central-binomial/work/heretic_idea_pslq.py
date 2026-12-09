# HERETIC opening: high-precision S_k and PSLQ against level-6 (sixth-root-of-unity) constants.
from mpmath import mp, mpf, pi, zeta, sqrt, clsin, pslq, log, quad, sin, identify
mp.dps = 60
def S(k):
    s = mpf(0); t = mpf(1)/2; n = 1
    while True:
        term = t / mpf(n)**k; s += term
        if abs(term) < mpf(10)**(-mp.dps-5): break
        t = t*(n+1)/(2*(2*n+1)); n += 1
    return s
Cl2 = clsin(2, pi/3); Cl4 = clsin(4, pi/3)
def Ls(n, th):  # log-sine integral Ls_n(th) = -int_0^th log^{n-1}|2 sin(t/2)| dt
    return -quad(lambda t: log(abs(2*sin(t/2)))**(n-1), [0, th])
r3 = sqrt(3)
for k in range(0,8): print(k, mp.nstr(S(k), 45))
def P(name, v, mc=10**6): print(name, pslq(v, maxcoeff=mc, maxsteps=10**6))
P("S0 ~ 1, pi*sqrt3", [S(0), 1, pi*r3])
P("S1 ~ pi*sqrt3", [S(1), pi*r3])
P("S2 ~ pi^2", [S(2), pi**2])
P("S3 ~ zeta3, pi*Cl2(pi/3)", [S(3), zeta(3), pi*Cl2])
P("S4 ~ pi^4", [S(4), pi**4], 10**8)
P("S5 ~ z5, pi^2 z3, pi Cl4, pi^3 Cl2", [S(5), zeta(5), pi**2*zeta(3), pi*Cl4, pi**3*Cl2])
P("S5 ~ ... + Ls5(pi/3)", [S(5), zeta(5), pi**2*zeta(3), pi*Cl4, pi**3*Cl2, Ls(5,pi/3)])
P("S6 ~ pi^6, z3^2, Cl2^2 pi^2, Cl2 Cl4", [S(6), pi**6, zeta(3)**2, pi**2*Cl2**2, Cl2*Cl4])
P("S6 ~ ... + pi*Ls5(pi/3), Ls6(pi/3)", [S(6), pi**6, zeta(3)**2, pi*Ls(5,pi/3), Ls(6,pi/3), pi*zeta(5)])
