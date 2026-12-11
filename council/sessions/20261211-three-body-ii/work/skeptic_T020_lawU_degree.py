"""SKEPTIC T020: audit of Law U item 5 (the count 4/2) on VISIONARY's own grid (visionary_T014_grid_newton.npy).
Question: on which set of zeta is the degree argument valid?  The signed count of preimages in the disc |w| <= rho is the
winding number of zeta(|w| = rho) about the target; it is -2 only for targets that the boundary image does not separate
from 0.  So the count '4 inside the deltoid, 2 outside' is a statement for |zeta| < r0(rho) := min_{|w|=rho} |zeta(w)|.
Columns of the grid: rho, psi, x, y, xi, eta, F, L, t1, t2, smin, ...   (read-only use of VISIONARY's data)"""
import numpy as np
R = np.load("visionary_T014_grid_newton.npy")
rho, psi, x, y, xi, eta, F, L, t1, t2, smin = R[:, :11].T
w = x + 1j*(2/np.sqrt(3))*y
zeta = xi + 1j*(np.sqrt(3)/2)*eta
rings = sorted(set(np.round(rho, 7)))
print("rings:", rings)
A, B = 0.0179169, 6.02031
ef = 3*A*A/(4*B); print("eps_f = %.6e, cusp radius 3 eps_f = %.6e, singular circle |w| = A/B = %.6f" % (ef, 3*ef, A/B))
def winding(z):
    d = np.angle(z[np.r_[1:len(z), 0]]/z); return d.sum()/(2*np.pi)
print("\nring rho | n pts | psi range (deg) | min|zeta|   max|zeta|  | winding of zeta about 0 (full circle by D3 if sector) | cubic-model min")
for r_ in rings:
    mk = np.isclose(rho, r_); o = np.argsort(psi[mk]); z = zeta[mk][o]; p = psi[mk][o]
    span = p.max()-p.min()
    # the grid may cover a sector only: extend by D3 (zeta(e^{2pi i/3} w) = e^{2pi i/3} zeta(w), zeta(conj w) = conj zeta(w))
    full = None
    if span > 6.0:      # full circle
        full = z
    cub = abs(-(1.5*A)*r_ - 0.75*B*r_**2*np.exp(-3j*np.linspace(0, 2*np.pi, 2001))).min()
    print("%.4f  %3d   [%6.1f, %6.1f]   %.6e  %.6e   %s   %.6e" % (r_, mk.sum(), np.degrees(p.min()), np.degrees(p.max()), abs(z).min(), abs(z).max(),
          ("%+.3f" % winding(full)) if full is not None else "sector", cub))
# six-term fit (VISIONARY's) to interpolate zeta on the outer circle and beyond-grid questions
def cols(w):
    wb = np.conj(w); r2 = abs(w)**2; c3 = (w**3).real
    return [-2*w, -3*wb**2, -4*r2*w, -2*(w*c3 + r2*1.5*wb**2), -6*r2**2*w, -2*c3*3*wb**2]
M = np.column_stack([np.concatenate([c.real, c.imag]) for c in cols(w)]); b = np.concatenate([zeta.real, zeta.imag])
c, *_ = np.linalg.lstsq(M, b, rcond=None); print("\nsix-term fit coefficients:", c, " max residual %.2e" % abs(M@c-b).max())
def zfit(w): return sum(ci*col for ci, col in zip(c, cols(w)))
th = np.linspace(0, 2*np.pi, 200001)
print("\nrho      r0 = min|zeta| on |w|=rho (fit)   winding    r0/(3 eps_f)   [cusps inside the valid region iff > 1]")
for r_ in (0.004, 0.005, 0.006, 0.007, 0.008, 0.009):
    z = zfit(r_*np.exp(1j*th)); print("%.4f   %.6e   %+.3f   %.4f" % (r_, abs(z).min(), winding(z[:-1]), abs(z).min()/(3*ef)))
# exact count of preimages of test targets inside |w| <= 0.009 with the fitted map (Newton from a fine grid of starts)
def count(target, rmax=0.009):
    rr = np.linspace(1e-5, rmax, 60); aa = np.linspace(0, 2*np.pi, 181)[:-1]
    W = (rr[:, None]*np.exp(1j*aa[None, :])).ravel()
    for _ in range(60):
        e = 1e-9; f = zfit(W)-target
        fx = (zfit(W+e)-zfit(W-e))/(2*e); fy = (zfit(W+1j*e)-zfit(W-1j*e))/(2*e)
        det = fx.real*fy.imag-fx.imag*fy.real
        dx = (-f.real*fy.imag+f.imag*fy.real)/det; dy = (-fx.real*f.imag+fx.imag*f.real)/det
        st = dx+1j*dy; st = np.where(abs(st) > 2e-3, st/abs(st)*2e-3, st); W = W+st
    ok = (abs(zfit(W)-target) < 1e-13) & (abs(W) <= rmax)
    sols = []
    for s in W[ok]:
        if all(abs(s-t) > 1e-7 for t in sols): sols.append(s)
    sg = []
    for s in sols:
        e = 1e-8; fx = (zfit(s+e)-zfit(s-e))/(2*e); fy = (zfit(s+1j*e)-zfit(s-1j*e))/(2*e)
        sg.append(int(np.sign(fx.real*fy.imag-fx.imag*fy.real)))
    return len(sols), sum(sg), sorted(np.round(np.abs(sols), 6))
print("\ncount of solutions of zeta(w) = target in |w| <= 0.009 (fitted map), and signed count (sum of sign det D zeta):")
for name, tg in [("0 (equal masses)", 0), ("0.5 ef e^{40i}", 0.5*ef*np.exp(1j*np.radians(40))), ("2 ef e^{100i}", 2*ef*np.exp(1j*np.radians(100))),
                 ("2.9 ef e^{60i} (towards a cusp direction?)", 2.9*ef*np.exp(1j*np.radians(60))), ("2.9 ef e^{0i}", 2.9*ef), ("2.9 ef e^{180i}", -2.9*ef),
                 ("3.05 ef e^{60i}", 3.05*ef*np.exp(1j*np.radians(60))), ("3.05 ef e^{180i}", -3.05*ef), ("3.3 ef e^{0i}", 3.3*ef), ("3.3 ef e^{60i}", 3.3*ef*np.exp(1j*np.radians(60))), ("3.3 ef e^{180i}", -3.3*ef),
                 ("4 ef e^{0i}", 4*ef), ("4 ef e^{60i}", 4*ef*np.exp(1j*np.radians(60))), ("4 ef e^{180 i}", -4*ef)]:
    n, s, rad = count(tg); print("  %-42s n = %d, signed = %+d, |w| of solutions: %s" % (name, n, s, rad))
