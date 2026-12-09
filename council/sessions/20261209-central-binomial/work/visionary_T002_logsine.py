# VISIONARY T002: S_k vs log-sine integrals at pi/6, and PSLQ probes.
from mpmath import mp, mpf, binomial, nsum, inf, quad, log, sin, pi, sqrt, zeta, clsin, pslq, polylog, exp, mpc, re, im, factorial
mp.dps = 60
def S(k):
    # term ratio is ~1/4, so direct summation converges fast
    s = mpf(0); n = 1; t = mpf(1)/2   # 1/binom(2,1)
    while True:
        term = t / mpf(n)**k
        s += term
        if abs(term) < mpf(10)**(-mp.dps-5): break
        # 1/binom(2n+2,n+1) = 1/binom(2n,n) * (n+1)/(2(2n+1))
        t = t * (n+1) / (2*(2*n+1)); n += 1
    return s
Sk = {k: S(k) for k in range(0, 7)}
for k in Sk: print("S_%d =" % k, mp.nstr(Sk[k], 50))
# generating function check: sum (2 sin th)^{2n}/(n^2 binom) = 2 th^2
th = mpf('0.4')
g = nsum(lambda n: (2*sin(th))**(2*n)/(n**2*binomial(2*n, n)), [1, inf])
print("arcsin^2 GF residual at th=0.4:", mp.nstr(g - 2*th**2, 5))
# log-sine representation  S_k = (-2)^k/(k-2)! * int_0^{pi/6} t log^{k-2}(2 sin t) dt , k>=2
for k in range(2, 7):
    I = quad(lambda t: t*log(2*sin(t))**(k-2), [0, pi/6])
    print("k=%d  logsine rep residual:" % k, mp.nstr(Sk[k] - (-2)**k/factorial(k-2)*I, 5))
Cl2 = clsin(2, pi/3)
print("S0 - (1/3+2pi sqrt3/27):", mp.nstr(Sk[0] - (mpf(1)/3 + 2*pi*sqrt(3)/27), 5))
print("S1 - pi sqrt3/9:", mp.nstr(Sk[1] - pi*sqrt(3)/9, 5))
print("S2 - pi^2/18:", mp.nstr(Sk[2] - pi**2/18, 5))
print("S3 - (2pi/3 Cl2(pi/3) - 4/3 zeta3):", mp.nstr(Sk[3] - (2*pi/3*Cl2 - mpf(4)/3*zeta(3)), 5))
print("PSLQ S4 vs pi^4, zeta3*log? , pi*Cl3?, Cl2^2:")
w = exp(mpc(0,1)*pi/3)
print(pslq([Sk[4], pi**4, pi*im(polylog(3, w)), Cl2**2, zeta(3)*log(3)], maxcoeff=10**6, maxsteps=10**6))
# weight 5 probe: basis of real weight-5 constants from 6th roots of unity (depth 1 only)
basis5 = [zeta(5), pi**2*zeta(3), pi*clsin(4, pi/3), pi**3*Cl2]
print("PSLQ S5 depth-1 basis [S5, z5, pi^2 z3, pi Cl4(pi/3), pi^3 Cl2(pi/3)]:", pslq([Sk[5]]+basis5, maxcoeff=10**6, maxsteps=10**6))
