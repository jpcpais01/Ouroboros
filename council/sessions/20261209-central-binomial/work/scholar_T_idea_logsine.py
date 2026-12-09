# SCHOLAR, idea round: log-sine representation of S_k and PSLQ probes.
from mpmath import mp, mpf, nsum, binomial, quad, log, sin, pi, zeta, clsin, clcos, pslq, sqrt, inf, polylog, exp, mpc
mp.dps = 60
def S(k): return nsum(lambda n: 1/(n**k*binomial(2*n,n)), [1, inf])
L = lambda t: log(2*sin(t/2))
a = pi/3
from math import factorial
# Claim: S_{k+2} = (-2)^k/k! * int_0^{pi/3} theta*L(theta)^k dtheta
for k in range(0,5):
    I = quad(lambda t: t*L(t)**k, [0, a])
    print("k+2=%d" % (k+2), "S=", mp.nstr(S(k+2),40), " diff=", mp.nstr(S(k+2)-(-2)**k/factorial(k)*I,5))
# generating function in z
z = mpf('0.3')
lhs = nsum(lambda n: 1/(n*(n-z)*binomial(2*n,n)), [1, inf])
rhs = quad(lambda t: t*(2*sin(t/2))**(-2*z), [0, a])
print("GF z=0.3 diff", mp.nstr(lhs-rhs,5))
# S_3 via Fourier series: (2pi/3) Cl_2(pi/3) - 4/3 zeta(3)
print("S3 - [(2pi/3)Cl2(pi/3) - 4zeta3/3] =", mp.nstr(S(3) - (2*pi/3*clsin(2,a) - 4*zeta(3)/3), 5))
print("Re Li3(e^{i pi/3}) - zeta3/3 =", mp.nstr(clcos(3,a)-zeta(3)/3,5))
# S_4 PSLQ
s4 = S(4)
print("S4/pi^4 =", mp.nstr(s4/pi**4, 40), pslq([s4, pi**4], maxcoeff=10**6, maxsteps=10**6))
print("S4 basis", pslq([s4, pi**4, pi*clsin(3,a), clsin(2,a)**2, sqrt(3)*pi*zeta(3)], maxcoeff=10**5, maxsteps=10**6))
# S_3 pslq
s3 = S(3)
print("S3 basis", pslq([s3, zeta(3), pi*clsin(2,a)], maxcoeff=10**5))
for k in (0,1,2): print("S%d"%k, mp.nstr(S(k),30))
print("S0 basis", pslq([S(0),1,pi*sqrt(3)],maxcoeff=1000), "S1", pslq([S(1),pi*sqrt(3)]), "S2", pslq([S(2),pi**2]))
# S_5 probe (weight 5 at pi/3)
s5 = S(5)
print("S5 basis", pslq([s5, zeta(5), pi**2*zeta(3), pi*clsin(4,a), pi**3*clsin(2,a)], maxcoeff=10**5, maxsteps=10**6))
