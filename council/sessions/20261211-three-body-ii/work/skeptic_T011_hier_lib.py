"""SKEPTIC T011: an independent family for testing the first law in REAL gravity, far from the eight:
symmetric relative periodic orbits of 'binary + third body' type (Broucke-Henon-like), any masses.
At t=0 the three bodies are on the x-axis with velocities along y (a perpendicular syzygy crossing);
at t=t1 they are again collinear, on a line at angle psi, with velocities perpendicular to that line.
Then q(t+2 t1) = R_{2 psi} q(t):  relative period T = 2 t1, rotation theta = 2 psi.
Jacobi vectors: rho1 = q1-q0, rho2 = q2 - com(0,1).  Scale fixed by |rho1(0)| = 1.
State: rho1(0)=(1,0), rho2(0)=(D,0), rho1'(0)=(0,w), rho2'(0)=(0,W).   G=1.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root

RT = AT = 1e-13

def bodies(rho1, rho2, m):
    m0, m1, m2 = m; M = m.sum(); mb = m0 + m1
    q0 = -(m1/mb)*rho1 - (m2/M)*rho2
    q1 = (m0/mb)*rho1 - (m2/M)*rho2
    q2 = (mb/M)*rho2
    return np.array([q0, q1, q2])

def rhs(t, y, m):
    x = y[:6].reshape(3, 2); v = y[6:12].reshape(3, 2)
    a = np.zeros((3, 2)); Uk = np.zeros(3)
    for i in range(3):
        for j in range(3):
            if i != j:
                d = x[j] - x[i]; r = np.sqrt(d @ d)
                a[i] += m[j]*d/r**3; Uk[i] += m[i]*m[j]/r
    Kk = 0.5*m*np.sum(v*v, axis=1)
    return np.concatenate([v.ravel(), a.ravel(), Kk, Uk])

def state0(D, w, W, m):
    x = bodies(np.array([1.0, 0.0]), np.array([D, 0.0]), m)
    v = bodies(np.array([0.0, w]), np.array([0.0, W]), m)
    return np.concatenate([x.ravel(), v.ravel(), np.zeros(6)])

def flow(y0, t, m):
    s = solve_ivp(rhs, (0, t), y0, args=(m,), method='DOP853', rtol=RT, atol=AT)
    return s.y[:, -1]

def jac(y, m):
    x = y[:6].reshape(3, 2); v = y[6:12].reshape(3, 2); mb = m[0]+m[1]
    r1 = x[1]-x[0]; r2 = x[2] - (m[0]*x[0]+m[1]*x[1])/mb
    v1 = v[1]-v[0]; v2 = v[2] - (m[0]*v[0]+m[1]*v[1])/mb
    return r1, r2, v1, v2

def EL(y, m):
    x = y[:6].reshape(3, 2); v = y[6:12].reshape(3, 2)
    K = 0.5*np.sum(m*np.sum(v*v, axis=1))
    U = sum(m[i]*m[j]/np.linalg.norm(x[i]-x[j]) for i in range(3) for j in range(i+1, 3))
    L = np.sum(m*(x[:, 0]*v[:, 1] - x[:, 1]*v[:, 0]))
    return K-U, L

def residual(D, t1, w, W, m):
    y = flow(state0(D, w, W, m), t1, m)
    r1, r2, v1, v2 = jac(y, m)
    cr = (r1[0]*r2[1]-r1[1]*r2[0])/(np.linalg.norm(r1)*np.linalg.norm(r2))
    return np.array([cr, r1 @ v1, r2 @ v2]), y

def guess(D, m, sign=+1):
    """two-circle guess; sign=+1 prograde outer orbit, -1 retrograde"""
    mb = m[0]+m[1]; M = m.sum()
    w = np.sqrt(mb); W = sign*np.sqrt(M/D)
    n1 = w; n2 = W/D
    return np.pi/abs(n1-n2), w, W

def solve_D(D, m, g):
    """orbit of the family with given D; unknowns (t1,w,W)"""
    f = lambda u: residual(D, u[0], u[1], u[2], m)[0]
    s = root(f, g, method='hybr', tol=1e-14)
    return s.x, np.abs(f(s.x)).max()

def data(D, u, m, psi_ref=None):
    t1, w, W = u
    y0 = state0(D, w, W, m)
    y = flow(y0, t1, m)
    r1, r2, v1, v2 = jac(y, m)
    psi = np.arctan2(r2[1], r2[0])
    if psi_ref is not None:                      # continuous lift
        psi += 2*np.pi*np.round((psi_ref-psi)/(2*np.pi))
    E, L = EL(y0, m)
    T, th = 2*t1, 2*psi
    Kk, Uk = y[12:15]/t1, y[15:18]/t1          # averages (half period = full period by symmetry)
    s = (Kk+Uk)/(2*abs(E))
    return dict(T=T, theta=th, E=E, L=L, Ts=T*abs(E)**1.5, Ls=L*abs(E)**0.5, s=s,
                virial=Uk.sum()/2/(2*abs(E)), y0=y0)

def closure(d, m):
    """direct check of q(T) = R_theta q(0) by integrating the full relative period"""
    y = flow(d['y0'], d['T'], m)
    c, s_ = np.cos(d['theta']), np.sin(d['theta']); R = np.array([[c, -s_], [s_, c]])
    x0 = d['y0'][:6].reshape(3, 2); v0 = d['y0'][6:12].reshape(3, 2)
    x = y[:6].reshape(3, 2); v = y[6:12].reshape(3, 2)
    return max(np.abs(x - x0 @ R.T).max(), np.abs(v - v0 @ R.T).max())
