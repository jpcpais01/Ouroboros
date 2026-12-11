"""INTUITIONIST T002, Test B (final form): mass law  dln T*/dln m3 = <K_3+U_3>/(2|E|)
on the figure-eight family in m3 (m1=m2=1; symmetric at the Euler point E_3, hence L=0 and theta=0).
The family FOLDS at m3 ~ 1.00005 (smallest singular value -> 0, see the last column), so the test uses m3 <= 1.00003.
Solver: half-period condition (body 3 at the origin, v1=v2 at tau/2)."""
import numpy as np
from scipy.optimize import least_squares
src = open('intuitionist_T002_masslaw.py').read().split('print("Mass law')[0]
exec(src)
def residH(u, m3):
    mm = np.array([1, 1, m3]); z = ic(u[0], u[1], m3)
    w = flow(z, u[2], mm)
    q = w[:6].reshape(3, 2); v = w[6:].reshape(3, 2)
    return np.array([q[2, 0], q[2, 1], v[0, 0] - v[1, 0], v[0, 1] - v[1, 1]])
h = 1e-5
ms = [1.0 + k * h for k in range(3, -13, -1)]
u = np.array([0.3471128135672417, 0.532726851767674, 6.3250 / 2])
# start at m3=1 then go up, then down
pts = {}
for seq in ([0, 1, 2, 3], [-k for k in range(1, 13)]):
    uu = pts[0][0].copy() if 0 in pts else u
    for k in seq:
        m3 = 1.0 + k * h
        sol = least_squares(residH, uu, args=(m3,), method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15)
        uu = sol.x
        mm = np.array([1, 1, m3]); z = ic(uu[0], uu[1], m3); E = energy(z, mm)
        pts[k] = (uu.copy(), 2 * uu[2] * abs(E) ** 1.5, E, np.abs(sol.fun).max(), np.linalg.svd(sol.jac, compute_uv=False)[-1])
print("  m3        T*             half-resid  FD dlnT*/dlnm3   law <K3+U3>/(2|E|)   diff      sum_k/(2|E|)   min sv")
for k in range(1, -11, -1):
    m3 = 1.0 + k * h
    lt = lambda j: np.log(pts[j][1]); lm = lambda j: np.log(1.0 + j * h)
    if k - 2 in pts and k + 2 in pts:
        fd = (-lt(k + 2) + 8 * lt(k + 1) - 8 * lt(k - 1) + lt(k - 2)) / (12 * h) * m3
    else:
        fd = (lt(k + 1) - lt(k - 1)) / (lm(k + 1) - lm(k - 1))
    uu, Ts, E, r, sv = pts[k]
    full = np.array([uu[0], uu[1], 2 * uu[2], 0.0])
    sh = shares(full, m3)
    law = sh[2] / (2 * abs(E))
    print("  %.5f  %.10f  %.0e   %.7f      %.7f     %+.1e   %.7f   %.4f" % (m3, Ts, r, fd, law, fd - law, sh.sum() / (2 * abs(E)), sv))
