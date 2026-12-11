"""SKEPTIC T022: independent integration of the class-II orbits that the census calls stable.
Nothing of the CRAFTSMAN's is used except the index formula (re-derived here from the traces).
Plain Cartesian equations + 12x12 variational equations, scipy DOP853 (no regularisation, no fixed step), rtol 1e-13 and 1e-11.
Li-Liao initial condition: q = (-1,0),(1,0),(0,0), v = (v1,v2),(v1,v2),(-2v1,-2v2), unit masses, period T from the catalogue."""
import numpy as np, sys, time
from scipy.integrate import solve_ivp
def rhs(t, y):
    q = y[:6].reshape(3, 2); out = np.empty_like(y); out[:6] = y[6:12]
    G = np.zeros((6, 6)); a = np.zeros((3, 2))
    for i, j in ((0, 1), (0, 2), (1, 2)):
        d = q[j]-q[i]; r2 = d@d; r = np.sqrt(r2); f = d/(r2*r)
        a[i] += f; a[j] -= f
        H = np.eye(2)/(r2*r) - 3*np.outer(d, d)/(r2*r2*r)      # d(f)/d(q_j) ; d(f)/d(q_i) = -H
        G[2*i:2*i+2, 2*j:2*j+2] += H; G[2*i:2*i+2, 2*i:2*i+2] -= H
        G[2*j:2*j+2, 2*i:2*i+2] += H; G[2*j:2*j+2, 2*j:2*j+2] -= H
    out[6:12] = a.ravel()
    Y = y[12:].reshape(12, 12); dY = np.empty((12, 12)); dY[:6] = Y[6:]; dY[6:] = G@Y[:6]
    out[12:] = dY.ravel(); return out
def indices(M):
    s1 = np.trace(M)-8; s2 = np.trace(M@M)-4; p = 0.5*(s1*s1-s2); r = np.sqrt(complex(s1*s1-4*p))
    return 0.5*(s1+r), 0.5*(s1-r)
rows = {'II.C_142': (0.4161228347, 0.3579128439, 158.2418427194), 'II.C_150': (0.5093497308, 0.1590840316, 162.6587265245),
        'II.C_164': (0.4156609919, 0.3579596922, 199.4409746332), 'I.A_1': (0.3471168881, 0.5327249454, 6.3259139829)}
for name in sys.argv[1:]:
    v1, v2, T = rows[name]
    x0 = np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1, -2*v2], float)
    for rtol in (1e-12, 1e-13, 3e-14):
        t0 = time.time()
        sol = solve_ivp(rhs, [0, T], np.concatenate([x0, np.eye(12).ravel()]), method='DOP853', rtol=rtol, atol=rtol*1e-2)
        xe = sol.y[:12, -1]; M = sol.y[12:, -1].reshape(12, 12); a, b = indices(M)
        Om = np.block([[np.zeros((6, 6)), np.eye(6)], [-np.eye(6), np.zeros((6, 6))]])
        print('%s rtol=%.0e  a=%+.8f%+.1ei  b=%+.8f%+.1ei  closure %.2e  sympl defect %.1e  |M| %.1e  steps %d  (%.0fs)' % (
            name, rtol, a.real, a.imag, b.real, b.imag, np.abs(xe-x0).max(), np.abs(M.T@Om@M-Om).max(), np.abs(M).max(), sol.t.size, time.time()-t0), flush=True)
