# INTUITIONIST, opening idea: the hexagonal-angle picture.
# Checks: (a) S_k = ((-2)^(k-2)/(k-2)!) * int_0^{pi/3} th*log(2 sin(th/2))^(k-2) dth
#         (b) master formula sum_n 1/(n(n-t) C(2n,n)) = int_0^{pi/3} th*(2 sin(th/2))^(-2t) dth
#         (c) S_0,S_1,S_2,S_3 closed forms; S_4 vs 17 pi^4/3240 (suspected from memory); PSLQ probe for S_5
from mpmath import mp, mpf, nsum, binomial, quad, log, sin, pi, sqrt, clsin, zeta, factorial, inf, pslq, polylog, exp, mpc, catalan
mp.dps = 60
def S(k): return nsum(lambda n: 1/(n**k*binomial(2*n,n)), [1, inf])
L = lambda th: log(2*sin(th/2))
for k in range(2,7):
    I = (-2)**(k-2)/factorial(k-2)*quad(lambda th: th*L(th)**(k-2), [0, pi/6, pi/3])
    print("k=%d  S_k=%s  |S_k - logsine|=%s" % (k, mp.nstr(S(k),30), mp.nstr(abs(S(k)-I),3)))
for t in [mpf('0.3'), mpf('-1.7'), mpf('0.9')]:
    lhs = nsum(lambda n: 1/(n*(n-t)*binomial(2*n,n)), [1, inf])
    rhs = quad(lambda th: th*(2*sin(th/2))**(-2*t), [0, pi/6, pi/3])
    print("t=%s master diff=%s" % (t, mp.nstr(abs(lhs-rhs),3)))
C = clsin(2, pi/3)
print("S0 diff", mp.nstr(abs(S(0)-(mpf(1)/3+2*pi*sqrt(3)/27)),3))
print("S1 diff", mp.nstr(abs(S(1)-pi*sqrt(3)/9),3))
print("S2 diff", mp.nstr(abs(S(2)-pi**2/18),3))
print("S3 diff", mp.nstr(abs(S(3)-(2*pi/3*C - mpf(4)/3*zeta(3))),3))
print("S4 diff", mp.nstr(abs(S(4)-17*pi**4/3240),3))
# S5 probe: weight-5 hexagonal constants
S5 = S(5)
w = exp(1j*pi/3)
cl4 = clsin(4, pi/3)      # Cl_4(pi/3)
ls5 = quad(lambda th: L(th)**4, [0,pi/6,pi/3])  # Ls_5(pi/3) up to sign
print("S5 =", mp.nstr(S5,40))
rel = pslq([S5, zeta(5), pi**2*zeta(3), pi*cl4, ls5], maxcoeff=10**6, maxsteps=10**6)
print("PSLQ S5 vs [z5, pi^2 z3, pi Cl4(pi/3), Ls5(pi/3)]:", rel)
