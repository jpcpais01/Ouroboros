"""SCHOLAR T032 checks.
(1) Duistermaat's corner term for closed curves: -1/2 sgn(Q) - 1/2 dim ker(Q) = neg(Q) - n for a symmetric 2n x 2n form Q.
(2) CRAFTSMAN's unfolding law (T031 sec 3) as the instance alpha = -chi*delta*e3 of Montaldi's universal family
    G_alpha(mu) = 1/2 mu.B mu + alpha.mu (J. Geom. Mech. 2014, eq. (2.1)): solve (B mu + alpha) x mu = 0.
"""
import sympy as sp, random
# (1)
random.seed(1); ok = 0
for trial in range(2000):
    n = random.randint(1, 4)
    pos = random.randint(0, 2*n); neg = random.randint(0, 2*n - pos); nul = 2*n - pos - neg
    lhs = sp.Rational(-1, 2)*(pos - neg) - sp.Rational(1, 2)*nul
    ok += (lhs == neg - n)
print("(1) corner-term identity: %d of 2000" % ok)
# (2)
b1, b2, chi, dl, m1, m2, m3 = sp.symbols('b1 b2 chi delta mu1 mu2 mu3', real=True)
mu = sp.Matrix([m1, m2, m3]); B = sp.diag(b1, b2, chi); alpha = sp.Matrix([0, 0, -chi*dl])
rho = B*mu + alpha                       # = B (mu - delta e3)
F = rho.cross(mu)
print("(2) field:", [sp.factor(f) for f in F])
L1 = chi*dl/(chi - b1); L2 = chi*dl/(chi - b2)
br1 = {m2: 0, m3: L1}; br2 = {m1: 0, m3: L2}
print("    branch 1 (mu2=0, mu3=L1, mu1 free): residual", [sp.simplify(f.subs(br1)) for f in F])
print("    branch 2 (mu1=0, mu3=L2, mu2 free): residual", [sp.simplify(f.subs(br2)) for f in F])
print("    on branch 1, rho - b1*mu =", list(sp.simplify((rho - b1*mu).subs(br1))))
print("    on branch 2, rho - b2*mu =", list(sp.simplify((rho - b2*mu).subs(br2))))
# linearisation on the planar family mu = t e3: transverse block determinant
t = sp.symbols('t', real=True)
Jac = F.jacobian(mu).subs({m1: 0, m2: 0, m3: t})
print("    transverse 2x2 determinant on mu=t e3:", sp.factor(Jac[:2, :2].det()))
# numbers of T031: b* = -4.0335, -2.1122, chi* = 11.829
for b in (-4.0335, -2.1122):
    print("    L_i/delta for b=%.4f: %.5f" % (b, 11.829/(11.829 - b)))
