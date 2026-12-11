"""SKEPTIC T011: checks for HERETIC T008.
(1) the 12/49: on the homothetic Lagrange solution (any masses) near collapse, (A1) in the clock dtau = I dt is
    Delta'' = -(12/49) tau^-2 Delta; solutions tau^{4/7} (= I) and tau^{3/7} (= t).  In the clock t with
    y = Delta/sqrt(I) the same equation is y'' = -(2/9) t^-2 y  (margin 1/36, not 1/196): the margin is clock-dependent.
(2) exact second solution on the whole homothetic cycle: Delta_2 = (1-cos u) sin u  (u = eccentric anomaly).
(3) the family y_beta = Delta / I^beta:  d/dt( I^{2beta-1} y' ) = - I^{2beta-1} V_beta y,
    V_beta = Q - 2 beta U/I + 4(1+beta) K_sh/I + (beta-1)(beta-1/2) Idot^2/I^2      (L = 0, any masses)
    [beta=0: (A1);  beta=1/2: Theorem S / SCHOLAR's S;  beta=1: HERETIC's (A2) with P = I V_1].
(4) F0(m) = min over shapes of Q I/U:  equals 2 iff the masses are equal (gradient at the equilateral shape);
    so P = 8 K_sh + (Q I - 2U) takes negative values for every unequal mass triple.
"""
import sympy as sp, numpy as np, mpmath as mpm

# (1) --------------------------------------------------------------------------------------------
t, M, s2, tau = sp.symbols('t M sigma2 tau', positive=True)
c = (sp.Rational(9, 2)*M)**sp.Rational(1, 3)
r = c*t**sp.Rational(2, 3)                       # parabolic-like collapse asymptotics; sides obey r'' = -M/r^2
assert sp.simplify(sp.diff(r, t, 2) + M/r**2) == 0
I = s2*r**2/M; K = s2*sp.diff(r, t)**2/(2*M); Q = 2*M/r**3
coef_tau = sp.simplify((4*K/I**2 + Q/I)/I * (sp.integrate(I, (t, 0, t)))**2)     # = c in  Delta'' = -c tau^-2 Delta
print("(1) Euler constant in the clock dtau = I dt:", coef_tau, "  1/4 - c =", sp.Rational(1, 4) - coef_tau)
U = s2/r; E0 = sp.simplify(K - U)
Om2 = sp.simplify(Q - U/I + 6*(K - sp.diff(I, t)**2/(8*I))/I)
print("    Euler constant in the clock t with y = Delta/sqrt(I):", sp.simplify(Om2*t**2), "  1/4 - c =", sp.Rational(1, 4) - sp.simplify(Om2*t**2))
# (2) --------------------------------------------------------------------------------------------
u, a = sp.symbols('u a', positive=True)
rr = a*(1-sp.cos(u)); dtdu = sp.sqrt(a**3/M)*(1-sp.cos(u))
d = lambda f: sp.diff(f, u)/dtdu
assert sp.simplify(d(d(rr)) + M/rr**2) == 0
II = s2*rr**2/M; KK = s2*d(rr)**2/(2*M); QQ = 2*M/rr**3
for name, De in (("Delta_1 = r^2", rr**2), ("Delta_2 = (1-cos u) sin u", (1-sp.cos(u))*sp.sin(u))):
    resid = sp.simplify(d(d(De)/II) + (4*KK/II**2 + QQ/II)*De)
    print(f"(2) residual of (A1) on the full homothetic cycle for {name}: {resid}")
# (3) (4) -----------------------------------------------------------------------------------------
mpm.mp.dps = 40
rng = np.random.default_rng(7)
def rand_state(m):
    """random L=0 state, centre of mass at rest"""
    while True:
        q = [mpm.mpc(*rng.normal(size=2)) for _ in range(3)]; v = [mpm.mpc(*rng.normal(size=2)) for _ in range(3)]
        Mt = sum(m)
        qc = sum(mi*qi for mi, qi in zip(m, q))/Mt; vc = sum(mi*vi for mi, vi in zip(m, v))/Mt
        q = [qi-qc for qi in q]; v = [vi-vc for vi in v]
        I = sum(mi*abs(qi)**2 for mi, qi in zip(m, q)); L = sum(mi*(qi.conjugate()*vi).imag for mi, qi, vi in zip(m, q, v))
        v = [vi - (L/I)*1j*qi for vi, qi in zip(v, q)]            # remove the rigid rotation
        return q, v
def derivs(m, q, v, order=3):
    """Taylor coefficients of q(t) up to given order from Newton's equations (automatic differentiation by mp.taylor is slow;
    use explicit acceleration and jerk)"""
    acc = []; jerk = []
    for i in range(3):
        a_ = 0; j_ = 0
        for j in range(3):
            if j != i:
                dq = q[j]-q[i]; dv = v[j]-v[i]; rr_ = abs(dq)
                a_ += m[j]*dq/rr_**3
                j_ += m[j]*(dv/rr_**3 - 3*dq*(dq.real*dv.real+dq.imag*dv.imag)/rr_**5)
        acc.append(a_); jerk.append(j_)
    return acc, jerk
def cross(a_, b_): return (a_.conjugate()*b_).imag
def dotp(a_, b_): return (a_.conjugate()*b_).real
worst = 0; negP = 0; n = 0
for trial in range(600):
    m = [mpm.mpf(x) for x in (rng.uniform(0.05, 3, size=3) if trial % 2 else (1, 1, 1))]
    q, v = rand_state(m); acc, jerk = derivs(m, q, v)
    u0, v0 = q[1]-q[0], q[2]-q[0]; u1, v1 = v[1]-v[0], v[2]-v[0]; u2, v2 = acc[1]-acc[0], acc[2]-acc[0]
    u3, v3 = jerk[1]-jerk[0], jerk[2]-jerk[0]
    D0 = cross(u0, v0); D1 = cross(u1, v0)+cross(u0, v1); D2 = cross(u2, v0)+2*cross(u1, v1)+cross(u0, v2)
    I0 = sum(mi*abs(qi)**2 for mi, qi in zip(m, q)); I1 = 2*sum(mi*dotp(qi, vi) for mi, qi, vi in zip(m, q, v))
    K = sum(mi*abs(vi)**2 for mi, vi in zip(m, v))/2
    U = sum(m[i]*m[j]/abs(q[i]-q[j]) for i in range(3) for j in range(i+1, 3))
    Qv = sum((m[i]+m[j])/abs(q[i]-q[j])**3 for i in range(3) for j in range(i+1, 3))
    I2 = 4*K - 2*U; Ksh = K - I1**2/(8*I0)
    for beta in (mpm.mpf(0), mpm.mpf(1)/2, mpm.mpf(1), mpm.mpf(-1)/3, mpm.mpf(7)/10):
        # y = D I^-beta ;  check  y'' + (2beta-1)(I'/I) y' + V_beta y = 0
        y0 = D0*I0**(-beta); y1 = D1*I0**(-beta) - beta*D0*I0**(-beta-1)*I1
        y2 = D2*I0**(-beta) - 2*beta*D1*I0**(-beta-1)*I1 + beta*(beta+1)*D0*I0**(-beta-2)*I1**2 - beta*D0*I0**(-beta-1)*I2
        V = Qv - 2*beta*U/I0 + 4*(1+beta)*Ksh/I0 + (beta-1)*(beta-mpm.mpf(1)/2)*I1**2/I0**2
        res = y2 + (2*beta-1)*(I1/I0)*y1 + V*y0
        scale = abs(y2) + abs((I1/I0)*y1) + abs(V*y0)
        worst = max(worst, abs(res)/scale)
    n += 1
print(f"(3) beta-family identity, {n} random L=0 states (half with random masses), beta in {{0,1/2,1,-1/3,7/10}}: worst relative residual {mpm.nstr(worst, 3)}")

def F(m, rs):          # Q I / U as a function of the three sides (r_k opposite to body k)
    Mt = sum(m); P = m[0]*m[1]*m[2]
    Q = sum((Mt-m[k])/rs[k]**3 for k in range(3)); I = sum((P/m[k])*rs[k]**2 for k in range(3))/Mt
    U = sum((P/m[k])/rs[k] for k in range(3)); return Q*I/U
from scipy.optimize import minimize
print("(4) F0(m) = min_shapes Q I/U  (=2 at the equilateral triangle for every m):")
for m in ([1, 1, 1], [1, 1, 0.9], [1, 0.8, 0.5], [1, 1, 0.1], [1, 0.1, 0.1], [1, 0.01, 0.001], [3, 2, 1]):
    m = np.array(m, float); best = 9
    for trial in range(40):
        x0 = rng.uniform(0.2, 1.8, size=2)
        def f(x):
            a_, b_ = abs(x[0])+1e-9, abs(x[1])+1e-9
            if not (abs(a_-b_) <= 1 <= a_+b_): return 9.0          # triangle inequality with third side 1
            return F(m, [a_, b_, 1.0])
        o = minimize(f, x0, method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14, maxiter=4000))
        best = min(best, o.fun)
    Mt = m.sum(); s2_ = m[0]*m[1]+m[0]*m[2]+m[1]*m[2]; P = m.prod()
    grad = [-3*(Mt-m[k])*s2_/Mt + 6*P/m[k] for k in range(3)]     # d(QI-2U)/dr_k at the equilateral shape (r=1)
    print(f"    m = {m}:  F0 = {best:.9f};  gradient of (QI-2U) at equilateral = {np.round(grad, 6)};  lower bound 1 + m0m1m2/(M w_max) = {1 + P/(Mt*max(m[0]*m[1], m[0]*m[2], m[1]*m[2])):.6f}")
