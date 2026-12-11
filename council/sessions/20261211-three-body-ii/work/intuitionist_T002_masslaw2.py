"""INTUITIONIST T002, Test B (second correction): the eight is nearly degenerate (multipliers exp(+-2 pi i 0.0084)),
so the m3-continuation must use tiny steps.  Mass law at L=0:  dln T*/dln m3 = <K_3+U_3>/(2|E|)."""
import numpy as np
from scipy.optimize import least_squares
src = open('intuitionist_T002_masslaw.py').read().split('print("Mass law')[0]
exec(src)
u = np.array([0.3471128135672417, 0.532726851767674, 6.3250, 0.0])
u, Ts, E, r, L = solveB(1.0, u)
print("m3=1: T*=%.10f resid=%.0e" % (Ts, r))
step = 2e-5
m3 = 1.0
pts = [(m3, u.copy(), Ts, E, r)]
for k in range(1, 26):
    m3 = 1.0 + k * step
    u, Ts, E, r, L = solveB(m3, u)
    pts.append((m3, u.copy(), Ts, E, r))
print("  m3, T*, theta, resid, FD dlnT*/dlnm3 (central), law, diff")
for k in range(1, len(pts) - 1):
    m3, uu, Ts, E, r = pts[k]
    fd = (np.log(pts[k + 1][2]) - np.log(pts[k - 1][2])) / (np.log(pts[k + 1][0]) - np.log(pts[k - 1][0]))
    if k % 4 == 0 or k == 1:
        sh = shares(uu, m3)
        law = sh[2] / (2 * abs(E))
        print("  %.5f  %.10f  %+.3e  %.0e  %.6f  %.6f  %+.1e" % (m3, Ts, uu[3], r, fd, law, fd - law))
