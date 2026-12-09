# CRAFTSMAN T002: master generating identity and log-sine representation, PSLQ at weight 5.
from mpmath import mp, mpf, binomial, nsum, inf, pi, sqrt, zeta, clsin, pslq, quad, log, sin, polylog, exp, mpc, catalan
import sympy as sp
mp.dps = 60
Cn = lambda n: binomial(2*n, n)
# (a) master identity: sum_n 1/(n(n-z)C(2n,n)) = int_0^{pi/3} theta (2 sin(theta/2))^{-2z} dtheta, |z|<1
for z in [mpf('0.3'), mpf('-0.77'), mpf('0.9'), mpc('0.2','0.5')]:
    L = nsum(lambda n: 1/(n*(n-z)*Cn(n)), [1, inf])
    R = quad(lambda t: t*(2*sin(t/2))**(-2*z), [0, pi/3])
    print("master z=%s  residual %s" % (z, mp.nstr(abs(L-R), 3)))
# (b) S_k = 2^{k-2}/(k-2)! * int_0^{pi/3} theta(-log(2 sin(theta/2)))^{k-2} dtheta
def S(k): return nsum(lambda n: 1/(n**k*Cn(n)), [1, inf])
for k in range(2, 8):
    I = quad(lambda t: t*(-log(2*sin(t/2)))**(k-2), [0, pi/3])
    print("k=%d  S_k - formula: %s" % (k, mp.nstr(S(k) - 2**(k-2)/mp.factorial(k-2)*I, 3)))
# (c) S_1, S_0 from h2(x)=2asin(x/2)^2 via theta = (x/2)d/dx
x = sp.symbols('x', positive=True)
h2 = 2*sp.asin(x/2)**2
h1 = sp.simplify(x/2*sp.diff(h2, x)); h0 = sp.simplify(x/2*sp.diff(h1, x))
print("h1 =", h1, "  S_1 =", sp.nsimplify(sp.simplify(h1.subs(x, 1))))
print("h0 =", sp.simplify(h0), "  S_0 =", sp.simplify(h0.subs(x, 1)))
# (d) weight-5 PSLQ for S_5
mp.dps = 80
s5 = S(5); r3 = sqrt(3)
Cl2 = clsin(2, pi/3); Cl4 = clsin(4, pi/3)
b = [s5, zeta(5), pi**2*zeta(3), pi**3*Cl2, pi*Cl4]
print("PSLQ S_5 (zeta5, pi^2 z3, pi^3 Cl2, pi Cl4):", pslq(b, maxcoeff=10**7, maxsteps=10**6))
# add Gl-type constant: Re/Im of Li_5(e^{i pi/3}) and Li_{4,1}-type unavailable; try Im Li_4, Re Li_5
w = exp(mpc(0,1)*pi/3)
b2 = b + [polylog(5, w).real]
print("PSLQ S_5 + ReLi5(w):", pslq(b2, maxcoeff=10**7, maxsteps=10**6))
