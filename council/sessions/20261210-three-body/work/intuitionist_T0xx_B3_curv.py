# Curvature sign of the strong-force pants metric in the global coordinate zeta = a + i b
#   g = lam |dzeta|^2,  lam = ((|z|^2+3)^2 + 4 b^2) / ((|z|^2+3) |z^2-1|^2)      (C_0 = inf, C_1,2 = -+1, Lagrange = +-i sqrt3)
# K = -(1/(2 lam)) Lap log lam.  log|z^2-1|^{-2} is harmonic off the punctures, so
#   K <= 0  <=>  Lap log P >= Lap log(|z|^2+3) = 12/(|z|^2+3)^2,   P = (|z|^2+3)^2 + 4 b^2.
import sympy as sp
a, b = sp.symbols('a b', real=True)
r2 = a**2 + b**2
lam = ((r2+3)**2 + 4*b**2)/((r2+3)*((a**2-b**2-1)**2 + 4*a**2*b**2))
# check lam against the definition (1/(|z|^2+3))(1 + 4/|z-1|^2 + 4/|z+1|^2)
lam_def = (1 + 4/((a-1)**2+b**2) + 4/((a+1)**2+b**2))/(r2+3)
print("lam formula identity residual:", sp.simplify(lam - lam_def))
P = (r2+3)**2 + 4*b**2
lapP = sp.diff(sp.log(P), a, 2) + sp.diff(sp.log(P), b, 2)
expr = sp.together(lapP - 12/(r2+3)**2)
num, den = sp.fraction(sp.factor(expr))
print("numerator of  Lap log P - 12/(r^2+3)^2 :", sp.factor(num))
print("denominator:", sp.factor(den))
# substitute u = a^2 >= 0, v = b^2 >= 0 to see the sign
u, v = sp.symbols('u v', nonnegative=True)
numuv = sp.expand(num.subs({a: sp.sqrt(u), b: sp.sqrt(v)}))
print("numerator in u=a^2, v=b^2:", sp.factor(numuv))
print("collected:", sp.Poly(numuv, u, v).as_expr())
# exact K at Euler point zeta = 0 and Lagrange zeta = i sqrt3
K = -sp.diff(sp.log(lam), a, 2)/(2*lam) - sp.diff(sp.log(lam), b, 2)/(2*lam)
print("K(Euler E_0: z=0) =", sp.nsimplify(sp.simplify(K.subs({a: 0, b: 0}))))
print("K(Lagrange: z=i sqrt3) =", sp.simplify(K.subs({a: 0, b: sp.sqrt(3)})))
