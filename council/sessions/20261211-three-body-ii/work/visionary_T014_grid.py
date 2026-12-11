"""VISIONARY T014: the eights as a graph over the SHARE plane.  Polar grid w = x + i(2/sqrt3) y = rho e^{i psi},
continuation along rays from Moore's eight (rho = 0) with the share-parametrised solver (no mass continuation, so
no folds are met if the Legendre claim is right).  Saves, per point: rho, psi, x, y, xi, eta, lnT*, L, t1, t2, sigma_min, residuals."""
import numpy as np, sys, time
import visionary_T014_lib as V
al = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
rmax = float(sys.argv[2]) if len(sys.argv) > 2 else 0.009
nr = int(sys.argv[3]) if len(sys.argv) > 3 else 18
nps = int(sys.argv[4]) if len(sys.argv) > 4 else 24
tag = sys.argv[5] if len(sys.argv) > 5 else "newton"
w0, res = V.moore(al); y = w0[:8]; o0 = V.observe(w0, al)
print("alpha=%.6f  eight: closure %.1e  T*=%.12f  nu_1=%.8f  nu_2=%.8f" % (al, res, o0['Ts'], np.arccos(min(o0['t1'],2)/2)/(2*np.pi), np.arccos(o0['t2']/2)/(2*np.pi)), flush=True)
rows = []; t0 = time.time()
for ip in range(nps):
    psi = 2*np.pi*ip/nps; w = w0.copy(); wprev = None
    for ir in range(1, nr+1):
        rho = rmax*ir/nr; tgt = np.array([rho*np.cos(psi), np.sqrt(3)/2*rho*np.sin(psi)])
        guess = w if wprev is None else 2*w - wprev
        wn, rF, rg, smin = V.solve_shares(guess, tgt, al)
        if not (rF < 1e-10 and rg < 1e-10):
            wn, rF, rg, smin = V.solve_shares(w, tgt, al)
        wprev, w = w, wn; o = V.observe(w, al)
        rows.append([rho, psi, o['x'], o['y'], o['xi'], o['eta'], np.log(o['Ts']/o0['Ts']), o['L'], o['t1'], o['t2'], smin, rF, rg, o['ssum']])
    print("ray psi=%5.1f deg done: max res %.1e, min sigma_min %.3f  (%.0fs)" % (np.degrees(psi), max(r[11] for r in rows[-nr:]), min(r[10] for r in rows[-nr:]), time.time()-t0), flush=True)
R = np.array(rows); np.save("visionary_T014_grid_%s.npy" % tag, R)
print("saved %d orbits; max closure %.1e, max share residual %.1e, max |L| %.1e, min sigma_min %.4f (at rho=0: see validate)" % (len(R), R[:, 11].max(), R[:, 12].max(), np.abs(R[:, 7]).max(), R[:, 10].min()))
