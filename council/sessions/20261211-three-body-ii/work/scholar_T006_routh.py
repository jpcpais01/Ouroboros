#!/usr/bin/env python3
"""SCHOLAR idea round: sanity check of the Gascheau-Routh law for the Lagrange relative equilibrium (planar, Newton).
Claim (classical, recalled): in the uniformly rotating frame (angular speed w, w^2 = M/a^3) the linearisation at the
equilateral relative equilibrium, restricted to centre of mass at rest (8 dims), has characteristic polynomial
    x^2 (x^2 + w^2) (x^4 + w^2 x^2 + (27/4) sigma w^4),   sigma = (m1 m2 + m2 m3 + m3 m1)/M^2,
so it is linearly (spectrally) stable iff 27 sigma < 1.
Exact check with sympy for a few rational mass triples."""
import sympy as sp
x = sp.symbols('x')
def check(ms):
    m = [sp.Rational(a) for a in ms]; M = sum(m); a = 1; w2 = M/a**3; w = sp.sqrt(w2)
    q0 = [sp.Matrix([0, 0]), sp.Matrix([1, 0]), sp.Matrix([sp.Rational(1, 2), sp.sqrt(3)/2])]
    c = sum((m[i]*q0[i] for i in range(3)), sp.zeros(2, 1))/M; q0 = [p-c for p in q0]
    X = sp.symbols('x0:6'); q = [sp.Matrix([X[2*i], X[2*i+1]]) for i in range(3)]
    U = sum(m[i]*m[j]/sp.sqrt((q[i]-q[j]).dot(q[i]-q[j])) for i in range(3) for j in range(i+1, 3))
    sub = {X[2*i+k]: q0[i][k] for i in range(3) for k in range(2)}
    H = sp.hessian(U, X).subs(sub)
    Minv = sp.diag(*[1/m[i//2] for i in range(6)])
    J = sp.kronecker_product(sp.eye(3), sp.Matrix([[0, 1], [-1, 0]]))
    # rotating frame: q'' = 2 w J q' + w^2 q + Minv grad U   (J = rotation by -90deg matrix [[0,1],[-1,0]])
    A = sp.Matrix(sp.BlockMatrix([[sp.zeros(6), sp.eye(6)], [w2*sp.eye(6)+Minv*H, 2*w*J]]))
    p = sp.factor(sp.simplify(A.charpoly(x).as_expr()))
    sigma = (m[0]*m[1]+m[1]*m[2]+m[2]*m[0])/M**2
    target = x**4*(x**2+w2)**2*(x**2+w2)*(x**4+w2*x**2+sp.Rational(27, 4)*sigma*w2**2)  # 12x12 incl. centre-of-mass block x^2 (x^2+w^2)... see below
    return p, sigma, w2
for ms in ([1, 1, 1], [1, 2, 3], [100, 1, 1], [1000, 1, 3]):
    p, sigma, w2 = check(ms)
    quartic = x**4+w2*x**2+sp.Rational(27, 4)*sigma*w2**2
    q, r = sp.div(sp.expand(p), sp.expand(quartic), x)
    print("m = %-14s 27*sigma = %-10s Routh quartic divides the 12x12 char. poly: %s ; cofactor = %s ; stable (27 sigma < 1): %s"
          % (ms, sp.nsimplify(27*sigma), r == 0, sp.factor(q), bool(27*sigma < 1)))
