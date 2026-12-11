"""INTUITIONIST T002: numerical test of the 'first law' of three-body families
     dT* = (1/2) L* dtheta  +  (T*/(2|E|)) sum_k <K_k+U_k> dln m_k
(T* = tau |E|^{3/2}, L* = L |E|^{1/2}, tau = relative period, theta = rotation per relative period).
Test A: the planar rotating-eight family (equal masses), continued in theta.
Test B: the eight continued in m_3 at L=0, theta=0 (mass law).
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

def rhs(t, z, m):
    q = z[:6].reshape(3, 2); v = z[6:].reshape(3, 2)
    a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j] - q[i]
                a[i] += m[j] * d / np.dot(d, d) ** 1.5
    return np.concatenate([v.ravel(), a.ravel()])

def flow(z, tau, m, dense=False):
    s = solve_ivp(rhs, (0, tau), z, args=(m,), method='DOP853', rtol=1e-13, atol=1e-13, dense_output=dense)
    return s if dense else s.y[:, -1]

def energy(z, m):
    q = z[:6].reshape(3, 2); v = z[6:].reshape(3, 2)
    K = 0.5 * sum(m[i] * v[i] @ v[i] for i in range(3))
    U = sum(m[i] * m[j] / np.linalg.norm(q[i] - q[j]) for i in range(3) for j in range(i + 1, 3))
    return K - U

def angmom(z, m):
    q = z[:6].reshape(3, 2); v = z[6:].reshape(3, 2)
    return sum(m[i] * (q[i, 0] * v[i, 1] - q[i, 1] * v[i, 0]) for i in range(3))

def rot(z, th):
    c, s = np.cos(th), np.sin(th)
    R = np.array([[c, -s], [s, c]])
    return (z.reshape(6, 2) @ R.T).ravel()

J = np.array([[0, -1], [1, 0]])
def Jz(z):
    return (z.reshape(6, 2) @ J.T).ravel()

# ---------------- Test A: rotating eights ----------------
m = np.ones(3)
z8 = np.array([0.97000436, -0.24308753, -0.97000436, 0.24308753, 0, 0,
               0.93240737 / 2, 0.86473146 / 2, 0.93240737 / 2, 0.86473146 / 2, -0.93240737, -0.86473146])
T8 = 6.32591398
E0 = energy(z8, m)

def resid(u, th, zref):
    z, tau = u[:12], u[12]
    r = rot(flow(z, tau, m), -th) - z
    q = z[:6].reshape(3, 2); v = z[6:].reshape(3, 2)
    g = [q.sum(0)[0], q.sum(0)[1], v.sum(0)[0], v.sum(0)[1],
         (z - zref) @ Jz(zref), (z - zref) @ rhs(0, zref, m), energy(z, m) - E0]
    return np.concatenate([r, g])

rows = []
for sign in (+1, -1):
    u = np.concatenate([z8, [T8]]); zref = z8.copy()
    ths = [0.0] + [sign * 0.02 * k for k in range(1, 9)]
    for th in ths:
        if sign == -1 and th == 0.0:
            continue
        sol = least_squares(resid, u, args=(th, zref), method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15)
        u = sol.x; zref = u[:12].copy()
        z, tau = u[:12], u[12]
        E, L = energy(z, m), angmom(z, m)
        rows.append((th, tau * abs(E) ** 1.5, L * abs(E) ** 0.5, np.abs(sol.fun).max()))
rows.sort()
rows = np.array(rows)
print("Test A: rotating eights, equal masses.  theta, T*, L*, max residual")
for r in rows:
    print("  %+.2f  %.10f  %+.10f  %.1e" % tuple(r))
print("  central differences: theta, dT*/dtheta, L*/2, ratio")
h = 0.02
for k in range(2, len(rows) - 2):
    # 4th-order central difference
    d = (-rows[k + 2, 1] + 8 * rows[k + 1, 1] - 8 * rows[k - 1, 1] + rows[k - 2, 1]) / (12 * h)
    print("  %+.2f  %+.9f  %+.9f  %s" % (rows[k, 0], d, rows[k, 2] / 2,
          ("%.6f" % (d / (rows[k, 2] / 2))) if abs(rows[k, 2]) > 1e-9 else "(L=0)"))
i0 = np.argmin(np.abs(rows[:, 0]))
d2 = (rows[i0 + 1, 1] - 2 * rows[i0, 1] + rows[i0 - 1, 1]) / h ** 2
dL = (rows[i0 + 1, 2] - rows[i0 - 1, 2]) / (2 * h)
print("  at L=0:  d2T*/dtheta2 = %.6f ,  (1/2) dL*/dtheta = %.6f ; dtheta/dL* = %.5f" % (d2, dL / 2, 1 / dL))

# ---------------- Test B: mass law ----------------
def ic(v1, v2, m3):
    return np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2 * v1 / m3, -2 * v2 / m3])

def residB(u, m3):
    mm = np.array([1, 1, m3]); z = ic(u[0], u[1], m3)
    return flow(z, u[2], mm) - z

def solveB(m3, u):
    sol = least_squares(residB, u, args=(m3,), method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15)
    u = sol.x; mm = np.array([1, 1, m3]); z = ic(u[0], u[1], m3)
    E = energy(z, mm)
    return u, u[2] * abs(E) ** 1.5, E, np.abs(sol.fun).max(), angmom(z, mm)

def shares(u, m3):
    mm = np.array([1, 1, m3]); z = ic(u[0], u[1], m3)
    s = flow(z, u[2], mm, dense=True)
    ts = np.linspace(0, u[2], 20001)
    Z = s.sol(ts)
    out = []
    for k in range(3):
        q = Z[:6].reshape(3, 2, -1); v = Z[6:].reshape(3, 2, -1)
        Kk = 0.5 * mm[k] * (v[k] ** 2).sum(0)
        Uk = sum(mm[k] * mm[j] / np.sqrt(((q[k] - q[j]) ** 2).sum(0)) for j in range(3) if j != k)
        f = Kk + Uk
        out.append(np.trapezoid(f, ts) / u[2])
    return np.array(out)

print("\nTest B: figure-eight family in m3 (m1=m2=1, L=0, periodic).")
u = np.array([0.3471128135672417, 0.532726851767674, 6.3250])
grid = [1.0, 1.05, 1.10, 1.15, 1.20]
res = {}
h = 1e-3
for m3 in grid:
    u, Ts, E, r, L = solveB(m3, u)
    um, Tm, _, rm, _ = solveB(m3 - h, u)
    up, Tp, _, rp, _ = solveB(m3 + h, u)
    fd = (np.log(Tp) - np.log(Tm)) / (np.log(m3 + h) - np.log(m3 - h))
    sh = shares(u, m3)
    pred = sh[2] / (2 * abs(E))
    print("  m3=%.2f  T*=%.9f  L=%.1e  resid=%.1e | dlnT*/dlnm3: FD=%.7f  law <K3+U3>/(2|E|)=%.7f | sum_k shares/(2|E|)=%.6f (5/2)"
          % (m3, Ts, L, max(r, rm, rp), fd, pred, sh.sum() / (2 * abs(E))))
