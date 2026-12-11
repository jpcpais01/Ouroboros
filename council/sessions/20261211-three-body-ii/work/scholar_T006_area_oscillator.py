#!/usr/bin/env python3
"""SCHOLAR idea round: the 'area oscillator' of the zero-angular-momentum planar three-body problem.

Claim (all masses, L = 0, centre of mass at rest):
    d/dt( Delta_dot / I ) = -(1/I) * (Lam + 4K/I) * Delta
  Delta = (q2-q1) x (q3-q1)  (signed area x2),  I = sum m_i |q_i|^2 (c.o.m. frame),
  Lam = sum_{i<j} (m_i+m_j)/r_ij^3,  K = kinetic energy.
Equivalently  Delta_ddot = -Lam*Delta + (I_dot/I)*Delta_dot - (4K/I)*Delta.

Part 1: check the identity pointwise at random L=0 states with random masses (exact algebra, mpmath 40 digits).
Part 2: figure-eight: integrate one period, count syzygies, compare with (1/pi) * oint omega dt,
        omega = sqrt(Lam + 4K/I), and evaluate the rigorous Pruefer error term and the Kepler bound.
"""
import mpmath as mp, numpy as np, random
from scipy.integrate import solve_ivp
mp.mp.dps = 40

def cross(a, b): return a[0]*b[1]-a[1]*b[0]

def acc(m, q):
    a = []
    for i in range(3):
        ax = ay = 0
        for j in range(3):
            if j != i:
                dx, dy = q[j][0]-q[i][0], q[j][1]-q[i][1]
                r3 = (dx*dx+dy*dy)**1.5 if not isinstance(dx, mp.mpf) else (dx*dx+dy*dy)**mp.mpf(1.5)
                ax += m[j]*dx/r3; ay += m[j]*dy/r3
        a.append((ax, ay))
    return a

def random_L0_state(rng):
    m = [mp.mpf(rng.uniform(0.2, 3)) for _ in range(3)]
    M = sum(m)
    q = [(mp.mpf(rng.uniform(-2, 2)), mp.mpf(rng.uniform(-2, 2))) for _ in range(3)]
    v = [(mp.mpf(rng.uniform(-2, 2)), mp.mpf(rng.uniform(-2, 2))) for _ in range(3)]
    # centre of mass at rest at origin
    cq = (sum(m[i]*q[i][0] for i in range(3))/M, sum(m[i]*q[i][1] for i in range(3))/M)
    cv = (sum(m[i]*v[i][0] for i in range(3))/M, sum(m[i]*v[i][1] for i in range(3))/M)
    q = [(q[i][0]-cq[0], q[i][1]-cq[1]) for i in range(3)]
    v = [(v[i][0]-cv[0], v[i][1]-cv[1]) for i in range(3)]
    # remove angular momentum by subtracting a rigid rotation  v_i -= w * J q_i
    L = sum(m[i]*cross(q[i], v[i]) for i in range(3))
    I = sum(m[i]*(q[i][0]**2+q[i][1]**2) for i in range(3))
    w = L/I
    v = [(v[i][0]+w*q[i][1], v[i][1]-w*q[i][0]) for i in range(3)]
    return m, q, v

def quantities(m, q, v):
    a = acc(m, q)
    d = lambda x, i, j: (x[i][0]-x[j][0], x[i][1]-x[j][1])
    Delta = cross(d(q, 1, 0), d(q, 2, 0))
    Ddot = cross(d(v, 1, 0), d(q, 2, 0)) + cross(d(q, 1, 0), d(v, 2, 0))
    Dddot = cross(d(a, 1, 0), d(q, 2, 0)) + 2*cross(d(v, 1, 0), d(v, 2, 0)) + cross(d(q, 1, 0), d(a, 2, 0))
    I = sum(m[i]*(q[i][0]**2+q[i][1]**2) for i in range(3))
    Idot = 2*sum(m[i]*(q[i][0]*v[i][0]+q[i][1]*v[i][1]) for i in range(3))
    K = sum(m[i]*(v[i][0]**2+v[i][1]**2) for i in range(3))/2
    r = {}
    for i in range(3):
        for j in range(i+1, 3):
            dx, dy = d(q, i, j); r[(i, j)] = (dx*dx+dy*dy)**0.5 if not isinstance(dx, mp.mpf) else mp.sqrt(dx*dx+dy*dy)
    Lam = sum((m[i]+m[j])/r[(i, j)]**3 for (i, j) in r)
    U = sum(m[i]*m[j]/r[(i, j)] for (i, j) in r)
    L = sum(m[i]*cross(q[i], v[i]) for i in range(3))
    return dict(Delta=Delta, Ddot=Ddot, Dddot=Dddot, I=I, Idot=Idot, K=K, Lam=Lam, U=U, L=L, r=r)

print("PART 1: identity  Delta'' = -Lam*Delta + (I'/I)*Delta' - (4K/I)*Delta  at random L=0 states, random masses")
rng = random.Random(20261211); worst = 0
for _ in range(200):
    m, q, v = random_L0_state(rng)
    Q = quantities(m, q, v)
    rhs = -Q['Lam']*Q['Delta'] + Q['Idot']/Q['I']*Q['Ddot'] - 4*Q['K']/Q['I']*Q['Delta']
    res = abs(Q['Dddot']-rhs)/(abs(Q['Dddot'])+1)
    worst = max(worst, res)
    assert abs(Q['L']) < mp.mpf(10)**-30
    # Kepler bound  Lam >= U^3/B^2,  B = sum (m_i m_j)^{3/2}/(m_i+m_j)^{1/2}
    B = sum((m[i]*m[j])**mp.mpf(1.5)/mp.sqrt(m[i]+m[j]) for i in range(3) for j in range(i+1, 3))
    assert Q['Lam'] >= Q['U']**3/B**2
print("  200 states, worst relative residual = %s   (40-digit arithmetic)" % mp.nstr(worst, 3))
print("  Kepler bound Lam >= U^3/B^2 held at all 200 states")
# and the identity FAILS without L = 0 (sanity: residual should be O(1))
m, q, v = random_L0_state(rng); v = [(v[i][0]-0.3*q[i][1], v[i][1]+0.3*q[i][0]) for i in range(3)]
Q = quantities(m, q, v)
rhs = -Q['Lam']*Q['Delta'] + Q['Idot']/Q['I']*Q['Ddot'] - 4*Q['K']/Q['I']*Q['Delta']
print("  control with L != 0: residual = %s (identity needs L=0)" % mp.nstr(abs(Q['Dddot']-rhs), 5))

print("\nPART 2: figure-eight (Simo's initial conditions), equal masses")
m = [1.0, 1.0, 1.0]
x1 = np.array([0.97000436, -0.24308753]); v3 = np.array([-0.93240737, -0.86473146])
y0 = np.concatenate([x1, -x1, [0, 0], -v3/2, -v3/2, v3]); T = 6.32591398
def rhs_ode(t, y):
    q = [(y[0], y[1]), (y[2], y[3]), (y[4], y[5])]
    a = acc(m, q)
    return np.concatenate([y[6:], np.array(a).ravel()])
sol = solve_ivp(rhs_ode, [0, T+0.02], y0, method='DOP853', rtol=1e-12, atol=1e-13, dense_output=True)
ts = np.linspace(0.01, T+0.01, 200001)   # one full period, not starting on a syzygy
Y = sol.sol(ts)
Delta = np.empty_like(ts); om = np.empty_like(ts); Ival = np.empty_like(ts); Uv = np.empty_like(ts)
for k in range(len(ts)):
    y = Y[:, k]
    q = [(y[0], y[1]), (y[2], y[3]), (y[4], y[5])]; v = [(y[6], y[7]), (y[8], y[9]), (y[10], y[11])]
    Q = quantities(m, q, v)
    Delta[k] = Q['Delta']; om[k] = np.sqrt(Q['Lam']+4*Q['K']/Q['I']); Ival[k] = Q['I']; Uv[k] = Q['U']
E = 0.5*sum(Y[6:, 0]**2) - Uv[0]
nraw = int(np.sum(Delta[:-1]*Delta[1:] < 0))
phase = np.trapezoid(om, ts)
g = np.log(om/Ival); err = 0.5*np.sum(np.abs(np.diff(g)))
B = 3/np.sqrt(2)
print("  E = %.9f, T = %.8f, T* = T|E|^1.5 = %.7f" % (E, T, T*abs(E)**1.5))
print("  raw syzygies per period n_raw = %d" % nraw)
print("  (1/pi) oint omega dt          = %.6f      [WKB / Bohr-Sommerfeld count]" % (phase/np.pi))
print("  rigorous Pruefer error bound (1/2pi) oint |d ln(omega/I)| = %.6f" % (err/np.pi))
print("  Kepler bound:  oint omega >= T (2|E|)^1.5 / B  : %.6f >= %.6f" % (phase, T*(2*abs(E))**1.5/B))
print("  => T*/n_raw = %.6f ;  WKB-Kepler ceiling pi*B/2^1.5 = 3pi/4 = %.6f" % (T*abs(E)**1.5/nraw, 3*np.pi/4))
print("  min, max of omega/|E|^1.5 : %.4f %.4f ;  U^1.5/B /|E|^1.5 min,max: %.4f %.4f" % (
    om.min()/abs(E)**1.5, om.max()/abs(E)**1.5, (Uv**1.5/B).min()/abs(E)**1.5, (Uv**1.5/B).max()/abs(E)**1.5))
