"""VISIONARY T014: validation of the integrator and of the share-parametrised solver on Moore's eight."""
import numpy as np, time
import visionary_T014_lib as V
t=time.time(); y, res = V.solve_masses(V.Y_EIGHT.copy(), 0.0, 0.0); print("Moore's eight: closure %.1e  (%.2fs)" % (res, time.time()-t))
w = np.concatenate([y, [0, 0]]); o = V.observe(w)
print("T* = %.12f   (SKEPTIC T011: 9.237681250716)   E=%.12f  L=%.1e" % (o['Ts'], o['E'], o['L']))
print("shares - 5/6 =", o['s']-5/6, " sum-5/2 = %.1e" % (o['ssum']-2.5))
for nm, t_ in (('mode 1', o['t1']), ('mode 2', o['t2'])):
    print("%s: trace %.12f  rotation number %.8f" % (nm, t_, np.arccos(t_/2)/(2*np.pi)))
print("Kapela-Simo (arXiv:1105.3235): nu_1 = 0.00842272, nu_2 = 0.29809253")
# step-size convergence
for N in (750, 1500, 3000):
    V.NSTEP = N; o2 = V.observe(w); print("N=%d: closure %.1e  T*-T*_ref %.1e  t1 %.12f  x %.2e" % (N, o2['res'], o2['Ts']-o['Ts'], o2['t1'], o2['x']))
V.NSTEP = 1500
# tangent against finite differences
m = V.masses(0, 0); F, Jy, Jm, M = V.closure_jac(y, m)
h = 1e-6; Jfd = np.zeros((8, 8))
for k in range(8):
    e = np.zeros(8); e[k] = h; Jfd[:, k] = (V.closure_jac(y+e, m)[0] - V.closure_jac(y-e, m)[0])/(2*h)
print("tangent vs finite differences (state): max diff %.1e" % np.abs(Jfd - Jy).max())
Jmfd = np.zeros((8, 3))
for k in range(3):
    e = np.zeros(3); e[k] = h; Jmfd[:, k] = (V.closure_jac(y, m+e)[0] - V.closure_jac(y, m-e)[0])/(2*h)
print("tangent vs finite differences (mass):  max diff %.1e" % np.abs(Jmfd - Jm).max())
t=time.time(); w2, rF, rg, smin = V.solve_shares(w, np.array([-0.001, 0.0005]), verbose=True); print("share solve: %.2fs, sigma_min %.3e" % (time.time()-t, smin))
o3 = V.observe(w2); print("xi=%.6e eta=%.6e  x=%.9f y=%.9f  L=%.2e  t1=%.9f" % (o3['xi'], o3['eta'], o3['x'], o3['y'], o3['L'], o3['t1']))
