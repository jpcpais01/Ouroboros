"""INTUITIONIST T002, Test B (corrected): mass law at L=0.
Family: the figure-eight continued in m3 (m1=m2=1), L=0, RELATIVE periodic (theta free: at L=0 the term L dtheta vanishes).
Law:  dln T*/dln m_k = <K_k+U_k>/(2|E|),   sum_k = 5/2.
"""
import numpy as np
from scipy.optimize import least_squares
import importlib.util, sys, io, contextlib
# reuse the integrator without re-running Test A
src = open('intuitionist_T002_firstlaw.py').read().split('# ---------------- Test A')[0]
exec(src)

def ic(v1, v2, m3):
    return np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2 * v1 / m3, -2 * v2 / m3])

def residB(u, m3):
    mm = np.array([1, 1, m3]); z = ic(u[0], u[1], m3)
    return rot(flow(z, u[2], mm), -u[3]) - z

def solveB(m3, u):
    sol = least_squares(residB, u, args=(m3,), method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15)
    u = sol.x; mm = np.array([1, 1, m3]); z = ic(u[0], u[1], m3)
    E = energy(z, mm)
    return u, u[2] * abs(E) ** 1.5, E, np.abs(sol.fun).max(), angmom(z, mm)

def shares(u, m3):
    mm = np.array([1, 1, m3]); z = ic(u[0], u[1], m3)
    s = flow(z, u[2], mm, dense=True)
    ts = np.linspace(0, u[2], 40001)
    Z = s.sol(ts); q = Z[:6].reshape(3, 2, -1); v = Z[6:].reshape(3, 2, -1)
    out = []
    for k in range(3):
        Kk = 0.5 * mm[k] * (v[k] ** 2).sum(0)
        Uk = sum(mm[k] * mm[j] / np.sqrt(((q[k] - q[j]) ** 2).sum(0)) for j in range(3) if j != k)
        f = Kk + Uk
        # Simpson
        hh = ts[1] - ts[0]
        out.append((f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum()) * hh / 3 / u[2])
    return np.array(out)

print("Mass law on the figure-eight family in m3 (m1=m2=1, L=0, relative periodic, theta free)")
u = np.array([0.3471128135672417, 0.532726851767674, 6.3250, 0.0])
h = 1e-3
for m3 in [1.0, 1.02, 1.04, 1.06, 1.08, 1.10]:
    u, Ts, E, r, L = solveB(m3, u)
    um, Tm, _, rm, _ = solveB(m3 - h, u)
    up, Tp, _, rp, _ = solveB(m3 + h, u)
    fd = (np.log(Tp) - np.log(Tm)) / (np.log(m3 + h) - np.log(m3 - h))
    sh = shares(u, m3)
    print("  m3=%.2f T*=%.9f theta=%+.6f resid=%.0e | dlnT*/dlnm3: FD=%.7f law=%.7f diff=%+.1e | sum=%.7f (5/2)"
          % (m3, Ts, u[3], max(r, rm, rp), fd, sh[2] / (2 * abs(E)), fd - sh[2] / (2 * abs(E)), sh.sum() / (2 * abs(E))))
