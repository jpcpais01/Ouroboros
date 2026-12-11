"""ARCHITECT T003: numerical test of the 'first law' of relative periodic families
      d(tau*|E|^{3/2}) = (1/2) |E|^{1/2} L dtheta
on Henon's family of rotating figure-eights (equal masses, G=1), and of the rotation floor
      tau |E|^{3/2} >= sigma2^{3/2}/(2 sqrt(2M)) * dist(theta, 2 pi Z).
Relative periodic orbit: z(tau) = R_theta z(0).  tau is held fixed (= T_8); theta varies.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

m = np.array([1.0, 1.0, 1.0])

def rhs(t, z):
    q = z[:6].reshape(3, 2); v = z[6:]
    a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j] - q[i]
                a[i] += m[j] * d / np.dot(d, d) ** 1.5
    return np.concatenate([v, a.ravel()])

def flow(z, tau):
    s = solve_ivp(rhs, (0, tau), z, method='DOP853', rtol=1e-13, atol=1e-13)
    return s.y[:, -1]

def rot(z, th):
    c, s = np.cos(th), np.sin(th)
    R = np.array([[c, -s], [s, c]])
    return (z.reshape(6, 2) @ R.T).ravel()

def EL(z):
    q = z[:6].reshape(3, 2); v = z[6:].reshape(3, 2)
    K = 0.5 * sum(m[i] * v[i] @ v[i] for i in range(3))
    U = sum(m[i] * m[j] / np.linalg.norm(q[i] - q[j]) for i in range(3) for j in range(i + 1, 3))
    L = sum(m[i] * (q[i, 0] * v[i, 1] - q[i, 1] * v[i, 0]) for i in range(3))
    return K - U, L

def resid(z, tau, th):
    r = rot(flow(z, tau), -th) - z
    q = z[:6].reshape(3, 2); v = z[6:].reshape(3, 2)
    return np.concatenate([r, 10 * q.sum(0), 10 * v.sum(0)])

x1 = np.array([0.97000436, -0.24308753]); v3 = np.array([-0.93240737, -0.86473146])
z0 = np.concatenate([x1, -x1, [0, 0], -v3 / 2, -v3 / 2, v3])
tau = 6.32591398
thetas = np.round(np.arange(0.0, 0.3001, 0.05), 10)
rows = []
z = z0.copy()
for th in thetas:
    sol = least_squares(resid, z, args=(tau, th), method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15)
    z = sol.x
    E, L = EL(z)
    rows.append((th, np.linalg.norm(sol.fun), E, L, tau * abs(E) ** 1.5, L * abs(E) ** 0.5))
    print("theta=%.2f  closure=%.1e  E=%.10f  L=%.10f  tau*=%.10f  L*=%.10f" % rows[-1])
rows = np.array(rows)
th, ts, Ls = rows[:, 0], rows[:, 4], rows[:, 5]
print("\nfirst-law test: Simpson over consecutive triples,  tau*(b)-tau*(a)  vs  (1/2) int L* dtheta")
for k in range(0, len(th) - 2, 2):
    lhs = ts[k + 2] - ts[k]
    h = th[k + 1] - th[k]
    rhs_ = 0.5 * h / 3 * (Ls[k] + 4 * Ls[k + 1] + Ls[k + 2])
    print("  [%.2f,%.2f]: d tau* = %.10e   (1/2)int L* = %.10e   ratio = %.8f" % (th[k], th[k + 2], lhs, rhs_, lhs / rhs_))
M = m.sum(); s2 = m[0] * m[1] + m[0] * m[2] + m[1] * m[2]
c = s2 ** 1.5 / (2 * np.sqrt(2 * M))
print("\nfloor constant c = sigma2^{3/2}/(2 sqrt(2M)) = %.6f (= half of L*_Lagrange = %.6f)" % (c, 0.5 * 3 / np.sqrt(2)))
print("min over family of tau*/|theta| (theta>0): %.4f  >= c ? %s" % (min(ts[1:] / th[1:]), min(ts[1:] / th[1:]) >= c))
