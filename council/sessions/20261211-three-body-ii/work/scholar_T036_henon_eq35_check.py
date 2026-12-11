"""SCHOLAR, stand-behind round. Henon, Celest. Mech. 15 (1977) 99-105, read in full (ADS scan
1977CeMec..15...99H).  His eqs (30)-(36), against the council's Theorem 1 and the homogeneous form
quoted in writeup section 3.2.

(30)  dT/dA = - dPhi/dE                      (T period, A angular momentum, Phi rotation angle, E energy)
(31)  Phi(lam^-2 E, lam A) = Phi(E, A)       (similarity of the N-body problem)
(32)  A Phi_A - 2 E Phi_E = 0
(33)  T_A = -(A / 2E) Phi_A
(35)  dT/dPhi = -A/(2E)   at normalised energy
(36)  dT/dPhi = (m+3)/(2m+2) * A/E   for a force proportional to r^m.

Council: T* = tau |E|^{3/2}, L* = L |E|^{1/2}, dT* = (1/2) L* dtheta;  for a potential homogeneous of degree
-alpha: d(tau |E|^p) = |E|^{p-1} (2-alpha)/(2 alpha) L dtheta, p = (2+alpha)/(2 alpha).
"""
import sympy as sp

E, A, lam, m, alpha = sp.symbols('E A lam m alpha', real=True)
Ls = sp.symbols('Lstar', positive=True)
Phi = sp.Function('Phi')
Tst = sp.Function('Tstar')

# scale-free family: T = T*(L*) |E|^{-3/2}, Phi = Phi(L*), L* = A |E|^{1/2}, with E<0
absE = -E
Lstar = A*sp.sqrt(absE)
T = Tst(Lstar)*absE**sp.Rational(-3, 2)
P = Phi(Lstar)

# (32) holds identically on a scale-free family
r32 = sp.simplify(A*sp.diff(P, A) - 2*E*sp.diff(P, E))
print("(32) residual on a scale-free family:", r32)

# (30) and (33) on a scale-free family, by the chain rule with symbols for the derivatives:
# x = L* = A sqrt(-E);  tp = dT*/dx,  pp = dPhi/dx
tp, pp = sp.symbols('tp pp', real=True)
x = Lstar
dT_dA = tp*sp.diff(x, A)*absE**sp.Rational(-3, 2)
dP_dE = pp*sp.diff(x, E)
dP_dA = pp*sp.diff(x, A)
r30 = sp.simplify(dT_dA + dP_dE)                 # Henon (30):  T_A + Phi_E = 0
r33 = sp.simplify(dT_dA + (A/(2*E))*dP_dA)       # Henon (33)
print("(30) residual on a scale-free family:", sp.factor(r30))
print("(33) residual on a scale-free family:", sp.factor(r33))
sol = sp.solve(sp.Eq(r30, 0), tp)
print("(30) holds iff tp =", sol, " i.e. dT* = (1/2) L* dPhi with L* = A sqrt(-E):",
      sp.simplify(sol[0] - x*pp/2) == 0)
print("(30) residual after imposing the council's law:", sp.simplify(r30.subs(tp, x*pp/2)))
print("(33) residual after imposing the council's law:", sp.simplify(r33.subs(tp, x*pp/2)))

# (35) at normalised energy E = -1:  T = T*, A = L*,  dT/dPhi = -A/(2E) = L*/2
print("(35) at E=-1: -A/(2E) =", sp.simplify((-A/(2*E)).subs(E, -1)), " council: L*/2 with L*=A")

# (36): force ~ r^m  <=>  potential homogeneous of degree m+1 = -alpha
c36 = ((m+3)/(2*m+2)).subs(m, -alpha-1)          # coefficient of A/E
council = (2-alpha)/(2*alpha)                      # coefficient of L dtheta at |E| = 1, i.e. of A/|E|
print("(36) coefficient of A/E with m=-alpha-1:", sp.simplify(c36), "; times (E -> -|E|):", sp.simplify(-c36),
      "; council:", council, "; difference:", sp.simplify(-c36 - council))
print("Newton (m=-2):", ((m+3)/(2*m+2)).subs(m, -2), "= -1/2, i.e. dT/dPhi = -A/(2E): eq (35)")
