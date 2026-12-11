"""ARCHITECT: exact check of the Lean statement Bridge.NewtonMassFamily.first_law on the Lagrange
(equilateral, circular) relative equilibria with arbitrary masses and arbitrary mass increments.

Family: side a = 1, masses m(s), theta = 2 pi fixed, tau = 2 pi / omega, omega^2 = M.
Lean statement:  dT*/ds = (1/2) |E|^{1/2} ( L theta' + sum_i (mu_i/m_i) int_0^tau (K_i + U_i) dt ),
with K_i + U_i = m_i |v_i|^2/2 + sum_{j != i} m_i m_j / r_ij  (shareEnergy), T* = tau |E|^{3/2}.
Also the sum rule sum_i int (K_i+U_i) = 5 |E| tau, and the virial int 2K = 2|E| tau.
"""
import sympy as sp
m1, m2, m3, mu1, mu2, mu3, s = sp.symbols('m1 m2 m3 mu1 mu2 mu3 s', positive=True)
ms = [m1, m2, m3]; mus = [mu1, mu2, mu3]
M = sum(ms); sig2 = m1*m2 + m1*m3 + m2*m3
# equilateral triangle, side 1, centre of mass at the origin
P = [sp.Matrix([0, 0]), sp.Matrix([1, 0]), sp.Matrix([sp.Rational(1, 2), sp.sqrt(3)/2])]
c = sum((ms[i]*P[i] for i in range(3)), sp.zeros(2, 1))/M
Q = [p - c for p in P]
om = sp.sqrt(M)
tau = 2*sp.pi/om
K_i = [ms[i]*om**2*(Q[i].dot(Q[i]))/2 for i in range(3)]          # |v_i| = omega |q_i|
U_i = [ms[i]*(M - ms[i]) for i in range(3)]                        # all r_ij = 1
K = sum(K_i); U = sig2; E = sp.simplify(K - U)
print("E + sig2/2 =", sp.simplify(E + sig2/2))
print("virial: int 2K - 2|E| tau =", sp.simplify(2*K*tau - 2*(-E)*tau))
print("sum rule: sum int (K_i+U_i) - 5|E| tau =", sp.simplify(sum(K_i[i] + U_i[i] for i in range(3))*tau - 5*(-E)*tau))
Tstar = tau*(-E)**sp.Rational(3, 2)
lhs = sum(sp.diff(Tstar, ms[i])*mus[i] for i in range(3))          # dT*/ds along m' = mu
rhs = sp.Rational(1, 2)*sp.sqrt(-E)*sum(mus[i]/ms[i]*(K_i[i] + U_i[i])*tau for i in range(3))  # theta' = 0
d = sp.simplify(lhs - rhs)
print("first law (mass form), Lagrange family: lhs - rhs =", d)
num = (lhs - rhs).subs({m1: 0.3, m2: 1.0, m3: 2.0, mu1: 0.7, mu2: -0.4, mu3: 1.3})
print("numeric at (0.3,1,2), mu=(0.7,-0.4,1.3):", sp.N(num, 30), " (lhs =", sp.N(lhs.subs({m1: 0.3, m2: 1.0, m3: 2.0, mu1: 0.7, mu2: -0.4, mu3: 1.3}), 12), ")")
# fixed masses, varying tau at fixed orbit: q(tau) = e^{i omega tau} q(0) for EVERY tau (relative equilibrium)
# theta = omega tau, T* = tau |E|^{3/2}: dT*/dtau = |E|^{3/2} must equal (1/2)|E|^{1/2} L omega
L = sum(ms[i]*om*Q[i].dot(Q[i]) for i in range(3))
print("fixed masses, s = tau: |E|^{3/2} - (1/2)|E|^{1/2} L omega =", sp.simplify((-E)**sp.Rational(3, 2) - sp.Rational(1, 2)*sp.sqrt(-E)*L*om))
