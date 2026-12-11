"""VISIONARY T014: (a) the count 4 / 2 at SCALENE masses, by direct Newton at fixed masses from the critical points of
the fitted potential;  (b) the multipliers of all eights found, against the Hessian prediction
   2 - t1 = (2 - t1)_Moore * det Hess Phi(w) / det Hess Phi(0)      [leading order at Simo's eight: -3 (2 - t1)_Moore, i.e.
   Simo's eight is hyperbolic with exponent sqrt(3) * 2 pi nu_1 per period];
(c) existence just inside / just outside the caustic along a scalene ray."""
import numpy as np, json
from scipy.optimize import fsolve
import visionary_T014_lib as V
c = json.load(open("visionary_T014_fit_newton.json"))
def zeta_of(w):
    wb = np.conj(w); r2 = abs(w)**2; c3 = (w**3).real
    return (c['|w|^2']*(-2*w) + c['Re w^3']*(-3*wb**2) + c['|w|^4']*(-4*r2*w) + c['|w|^2 Re w^3']*(-2*(w*c3 + 1.5*r2*wb**2))
            + c['|w|^6']*(-6*r2**2*w) + c['(Re w^3)^2']*(-6*c3*wb**2))
def hessdet(w, h=1e-7):
    f = lambda w_: np.array([-zeta_of(w_).real, -zeta_of(w_).imag*2/np.sqrt(3)])
    dx = (f(w+h) - f(w-h))/(2*h); dw = 1j*(2/np.sqrt(3))*h; dy = (f(w+dw) - f(w-dw))/(2*h)
    return dx[0]*dy[1] - dx[1]*dy[0]
def crit(z):
    """all solutions w of zeta_of(w) = z in the disc |w| < 0.009 (multi-start)"""
    sols = []
    for r in (0.0005, 0.002, 0.004, 0.006, 0.008):
        for p in np.arange(0, 360, 20):
            w0 = r*np.exp(1j*np.radians(p))
            s, info, ok, msg = fsolve(lambda v: [(zeta_of(v[0]+1j*v[1]) - z).real*1e4, (zeta_of(v[0]+1j*v[1]) - z).imag*1e4], [w0.real, w0.imag], full_output=True, xtol=1e-14)
            w = s[0] + 1j*s[1]
            if ok == 1 and abs(zeta_of(w) - z) < 1e-13 and abs(w) < 0.009 and all(abs(w - t) > 1e-7 for t in sols): sols.append(w)
    return sols
wM, _ = V.moore(1.0); oM = V.observe(wM); th0 = 2 - oM['t1']; D0 = hessdet(0j)
def report(z, label):
    xi, eta = z.real, z.imag*2/np.sqrt(3); m = V.masses(xi, eta)
    print("\n%s  zeta = %.3e * exp(%.0f deg i),  masses = (%.9f, %.9f, %.9f)" % (label, abs(z), np.degrees(np.angle(z)), *m))
    sols = crit(z); found = []
    for w in sols:
        x, y = w.real, w.imag*np.sqrt(3)/2
        ws, rF, rg, smin = V.solve_shares(wM, np.array([x, y]))                       # orbit with these shares (regular problem)
        yv, res = V.solve_masses(ws[:8], xi, eta)                                       # then Newton at the EXACT masses
        o = V.observe(np.concatenate([yv, [xi, eta]]))
        pred = th0*hessdet(w)/D0
        print("   w=(%+.6f,%+.6f)  closure %.0e  shares-5/6=(%+.6f,%+.6f,%+.6f)  ln(T*/T*_8)=%+.4e  2-t1=%+.5e (Hessian law: %+.5e)  t2=%.4f  %s"
              % (w.real, w.imag, res, *(o['s']-5/6), np.log(o['Ts']/oM['Ts']), 2-o['t1'], pred, o['t2'], "ELLIPTIC" if abs(o['t1']) < 2 else "hyperbolic"))
        found.append(o)
    print("   => %d eights (potential predicts %d)" % (len(found), len(sols)))
    return found
print("Moore: 2 - t1 = %.6e, t2 = %.6f" % (th0, oM['t2']))
f = report(0j, "(a0) equal masses:")
print("   leading-order prediction at Simo's eights: 2 - t1 = -3 * %.6e = %.6e;  exponent sqrt(3)*2 pi nu_1 = %.5f, measured arccosh(t1/2) = %.5f"
      % (th0, -3*th0, np.sqrt(3)*np.arccos(oM['t1']/2), np.arccosh(max(o['t1'] for o in f)/2)))
ef = 4.029977e-5
report(0.5*ef*np.exp(1j*np.radians(40)), "(a1) scalene, inside the deltoid:")
report(2.0*ef*np.exp(1j*np.radians(100)), "(a2) scalene, outside (2 eps_f at 100 degrees):")
report(2.5*ef*np.exp(1j*np.radians(40)), "(a3) scalene, outside:")
report(10*ef*np.exp(1j*np.radians(200)), "(a4) scalene, far outside (the second eight has |w| > 0.009, beyond the fitted disc):")
# (c) the caustic radius along the ray at 40 degrees, from the deltoid formula and from existence
ps = np.linspace(0, 2*np.pi, 400001); d = -ef*(2*np.exp(1j*ps) + np.exp(-2j*ps)); k = np.argmin(abs(np.angle(d*np.exp(-1j*np.radians(40)))) + 10*(abs(d) > 2*ef))
print("\n(c) deltoid radius along the 40-degree ray: %.5e = %.4f eps_f" % (abs(d[k]), abs(d[k])/ef))
for fac in (0.99, 1.01):
    report(fac*abs(d[k])*np.exp(1j*np.radians(40)), "(c) %.2f x deltoid radius on the 40-degree ray:" % fac)
