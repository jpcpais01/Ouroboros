"""VISIONARY T014: analysis of the share-plane grid.
Legendre form of Conjecture U:  the eights are the graph  (xi, eta) = -grad Phi(x, y),  Phi a D_3-invariant function of
w = x + i (2/sqrt3) y,   Phi = c2 |w|^2 + c3 Re w^3 + c4 |w|^4 + c5 |w|^2 Re w^3 + c6 |w|^6 + c6' (Re w^3)^2 + ...
with c2 = 3A/4, c3 = B/4.  Parameter-free test: A, B from two numbers of SKEPTIC T011 on the isosceles line
(x_Simo = -0.006044426, ln m_fold = ln(1+4.030058e-5)), then everything else is predicted."""
import numpy as np, sys
tag = sys.argv[1] if len(sys.argv) > 1 else "newton"
al = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
import visionary_T014_lib as V
_w, _ = V.moore(al); _o = V.observe(_w, al)
R = np.load("visionary_T014_grid_%s.npy" % tag)
rho, psi, x, y, xi, eta, F, L, t1, t2, smin = R[:, :11].T
w = x + 1j*(2/np.sqrt(3))*y
zeta = xi + 1j*(np.sqrt(3)/2)*eta            # dual complex coordinate: xi dx + eta dy = Re(conj(zeta) dw)
# Phi(w) real, D_3-invariant  =>  zeta = -2 dPhi/d conj(w)
def basis(w):
    """columns: -2 d/d conj(w) of the candidate monomials (invariant ones first, then forbidden ones as a control)"""
    wb = np.conj(w); r2 = abs(w)**2; c3 = (w**3).real
    cols = {
     '|w|^2':        -2*w,
     'Re w^3':       -3*wb**2,
     '|w|^4':        -4*r2*w,
     '|w|^2 Re w^3': -2*(w*c3 + r2*1.5*wb**2),
     '|w|^6':        -6*r2**2*w,
     '(Re w^3)^2':   -2*c3*3*wb**2,
     # controls (must vanish by symmetry):
     'Im w^3':       -3j*wb**2*(-1),
     'Re w^2':       -2*wb,
     'Re w^4':       -4*wb**3,
    }
    return cols
cols = basis(w); names = list(cols)
def fit(nm, mask=None):
    mask = np.ones(len(w), bool) if mask is None else mask
    M = np.column_stack([np.concatenate([cols[n][mask].real, cols[n][mask].imag]) for n in nm])
    b = np.concatenate([zeta[mask].real, zeta[mask].imag])
    c, *_ = np.linalg.lstsq(M, b, rcond=None); r = M@c - b
    return dict(zip(nm, c)), np.abs(r).max(), np.abs(b).max()
print("grid '%s': %d orbits, rho <= %.4f;  max|L| = %.1e;  sigma_min of the share-parametrised Jacobian in [%.4f, %.4f]" % (tag, len(R), rho.max(), abs(L).max(), smin.min(), smin.max()))
print("\n(1) D_3-invariant fits of zeta = xi + i(sqrt3/2) eta = -2 dPhi/d conj(w):")
for nm in (names[:2], names[:4], names[:6], names):
    c, rmax, bmax = fit(nm)
    print("  %d terms: max residual %.2e (of %.2e)   " % (len(nm), rmax, bmax) + "  ".join("%s: %.8g" % kv for kv in c.items()))
c, _, _ = fit(names[:6]); A = 4*c['|w|^2']/3; B = 4*c['Re w^3']
print("  => A = %.8f, B = %.6f  (cubic model Phi = (A/2) sum s_k^2 + B s_1 s_2 s_3);  A/B = %.9f" % (A, B, A/B))
# (2) parameter-free prediction from SKEPTIC's two numbers
xS, ef = -0.006044426, np.log(1+4.030058e-5)
AB = -xS/2; A0 = ef*(4/3)/AB; B0 = A0/AB
print("\n(2) from SKEPTIC T011 (x_Simo, fold):  A0 = %.8f, B0 = %.6f;  predicted excess A0^3/B0^2 = %.6e (measured 1.623921e-07)" % (A0, B0, A0**3/B0**2))
pred = (3*A0/4)*cols['|w|^2'] + (B0/4)*cols['Re w^3']
for r_ in sorted(set(np.round(rho, 6)))[1::2]:
    mk = np.isclose(rho, r_)
    print("   rho=%.4f: max|zeta_pred - zeta| / max|zeta| = %.2e   (max|zeta| = %.3e)" % (r_, abs(pred-zeta)[mk].max()/abs(zeta)[mk].max(), abs(zeta)[mk].max()))
# first law / potential: Phi_data = F - x xi - y eta  against the fitted Phi
c6, _, _ = fit(names[:6])
r2 = abs(w)**2; c3r = (w**3).real
Phi_fit = c6['|w|^2']*r2 + c6['Re w^3']*c3r + c6['|w|^4']*r2**2 + c6['|w|^2 Re w^3']*r2*c3r + c6['|w|^6']*r2**3 + c6['(Re w^3)^2']*c3r**2
Phi_dat = F - x*xi - y*eta
print("\n(3) first law on the 2-parameter family: Phi := ln(T*/T*_8) - x xi - y eta  vs the potential of the fitted gradient:")
print("    max |Phi_data - Phi_fit| = %.2e   (max |Phi| = %.2e)" % (abs(Phi_dat-Phi_fit).max(), abs(Phi_dat).max()))
# (4) stability: 2 - t1 against det Hess Phi
def hessdet(c, w):
    """det of the Hessian of Phi in the (x, y) coordinates, from the fitted coefficients (numerical differentiation of the model gradient)"""
    h = 1e-7
    def grad(w_):
        cc = basis(w_); z = sum(c[n]*cc[n] for n in c); return -z.real, -z.imag*2/np.sqrt(3)       # (dPhi/dx, dPhi/dy)
    gxp, gyp = grad(w+h); gxm, gym = grad(w-h); pxx = (gxp-gxm)/(2*h); pyx = (gyp-gym)/(2*h)
    dw = 1j*(2/np.sqrt(3))*h
    gxp, gyp = grad(w+dw); gxm, gym = grad(w-dw); pxy = (gxp-gxm)/(2*h); pyy = (gyp-gym)/(2*h)
    return pxx*pyy - pxy*pyx
D = hessdet(c6, w); D0 = hessdet(c6, np.array([0j]))[0]
th0sq = 2 - _o['t1']
print("\n(4) stability index of mode 1 against the Hessian of Phi:   prediction  (2 - t1) / (2 - t1)_Moore = det Hess Phi / det Hess Phi(0)")
ratio = (2 - t1)/th0sq/(D/D0)
far = abs(D/D0) > 0.15
print("    det Hess Phi(0) = %.6e (= 3A^2 = %.6e);  (2-t1)_Moore = %.9e" % (D0, 3*A**2, th0sq))
print("    ratio over the %d grid points with |D/D0| > 0.15:  min %.5f  max %.5f" % (far.sum(), ratio[far].min(), ratio[far].max()))
print("    sign(2 - t1) == sign(det Hess Phi) at %d of %d grid points" % ((np.sign(2-t1) == np.sign(D)).sum(), len(D)))
# zero curves along rays
print("    ray: rho where t1 = 2 | rho where det Hess Phi = 0 | cubic model A/B = %.6f" % (A/B))
for p_ in sorted(set(np.round(psi, 6)))[:9]:
    mk = np.isclose(psi, p_); rr = rho[mk]; a = (2-t1)[mk]; b = D[mk]
    k = np.where(np.sign(a[:-1]) != np.sign(a[1:]))[0]
    if len(k) == 0: continue
    k = k[0]; ra = rr[k] + (rr[k+1]-rr[k])*a[k]/(a[k]-a[k+1])
    k = np.where(np.sign(b[:-1]) != np.sign(b[1:]))[0][0]; rb = rr[k] + (rr[k+1]-rr[k])*b[k]/(b[k]-b[k+1])
    print("      psi=%5.1f:  %.6f | %.6f" % (np.degrees(p_), ra, rb))
# (5) the caustic in the mass plane: image of the singular circle under the fitted gradient map
from scipy.optimize import brentq
ps = np.linspace(0, 2*np.pi, 721); cz = []
for p_ in ps:
    f = lambda r_: hessdet(c6, np.array([r_*np.exp(1j*p_)]))[0]
    r_ = brentq(f, 0.3*abs(A/B), 3*abs(A/B)); cc = basis(np.array([r_*np.exp(1j*p_)])); cz.append(sum(c6[n]*cc[n][0] for n in c6))
cz = np.array(cz)
print("\n(5) caustic (image of det Hess Phi = 0) in the plane zeta = xi + i(sqrt3/2) eta, xi = ln m3 - ln sqrt(m1 m2), eta = ln(m1/m2):")
k_c = [0, 240, 480]; k_f = [360, 600, 120]
print("    cusps  (psi = 0, 120, 240):  zeta = " + ", ".join("%.4e%+.4ei" % (cz[k].real, cz[k].imag) for k in k_c) + "   |zeta| = %.5e" % abs(cz[0]))
print("    folds  (psi = 180, 300, 60): zeta = " + ", ".join("%.4e%+.4ei" % (cz[k].real, cz[k].imag) for k in k_f) + "   |zeta| = %.5e" % abs(cz[360]))
print("    cusp radius / inradius = %.5f   (deltoid: 3);   SKEPTIC's fold: ln m3 = %.5e;  VISIONARY T004 pitchfork fit: -1.2107e-4" % (abs(cz[0])/abs(cz[360]), ef))
psf = np.linspace(0, 2*np.pi, 200001)
kin = 360 if abs(cz[360]) < abs(cz[0]) else 0; kout = 360 - kin; rf = cz[kin].real      # fold point (signed), cusp at -3 rf
delt = -rf*(2*np.exp(1j*psf) + np.exp(-2j*psf))
# compare the caustic with the exact deltoid of the same inradius (as curves: distance from each caustic point to the deltoid)
dist = np.array([abs(delt - z).min() for z in cz])
print("    max distance from the caustic to the exact deltoid of the same inradius: %.2e  (= %.4f%% of the inradius)" % (dist.max(), 100*dist.max()/abs(rf)))
print("    SUMMARY alpha=%.6f A=%.8f B=%.6f nu1=%.8f inradius=%.6e cuspratio=%.6f c4=%.5f" % (al, A, B, np.arccos(min(_o['t1'], 2)/2)/(2*np.pi), rf, abs(cz[kout])/abs(cz[kin]), c6['|w|^4']))
area = 0.5*abs(np.sum(cz.real[:-1]*np.diff(cz.imag) - cz.imag[:-1]*np.diff(cz.real)))
print("    area enclosed = %.5e  (deltoid 2 pi eps_f^2 = %.5e)" % (area, 2*np.pi*abs(cz[360])**2))
np.save("visionary_T014_caustic_%s.npy" % tag, np.column_stack([ps, cz.real, cz.imag]))
import json; json.dump({k: float(v) for k, v in c6.items()}, open("visionary_T014_fit_%s.json" % tag, "w"), indent=1)
