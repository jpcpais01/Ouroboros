"""CRAFTSMAN T013: analysis of the planar rotating eights (Henon's family, CFM Gamma_3), equal masses.
Input: craftsman_T013_roteight.json (pseudo-arclength continuation from the eight, fixed energy)."""
import numpy as np, json, os, sys
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T013_cont as C
R = json.load(open(os.path.join(here, 'craftsman_T013_roteight.json')))
th = np.array([r['theta'] for r in R]); Ts = np.array([r['Ts'] for r in R]); Ls = np.array([r['Ls'] for r in R])
a = np.array([r['a'][0] for r in R]); b = np.array([r['b'][0] for r in R]); c = np.array([r['c'] for r in R]); rmin = np.array([r['rmin'] for r in R])
print(f"{len(R)} orbits, theta in [0, {th[-1]:.4f}], max residual {max(r['res'] for r in R):.1e}, max symplectic defect {max(r['sympl'] for r in R[:-3]):.1e} (last 3: {max(r['sympl'] for r in R[-3:]):.1e})")
print("theta monotone along the branch:", bool(np.all(np.diff(th) > 0)), "  L* monotone:", bool(np.all(np.diff(Ls) < 0)), "  max |imag a| =", max(abs(r['a'][1]) for r in R))
# first law
sp = CubicSpline(th, Ts); d = sp(th, 1)
k = slice(3, len(R)-6)
print("first law dT*/dtheta = L*/2: max |ratio-1| on interior points =", np.abs(d[k]/(Ls[k]/2)-1).max())
from scipy.integrate import quad
spL = CubicSpline(th, Ls)
print("  integrated: T*(end)-T*(0) =", Ts[-8]-Ts[0], "  (1/2) int L* dtheta =", 0.5*spL.integrate(0, th[-8]), " diff", Ts[-8]-Ts[0]-0.5*spL.integrate(0, th[-8]))
# small-theta expansions
n = np.searchsorted(th, 0.6)
pL = np.polyfit(th[:n], Ls[:n]/np.where(th[:n] == 0, 1, th[:n]), 4) if False else None
A = np.vstack([th[1:n], th[1:n]**3, th[1:n]**5]).T
cf = np.linalg.lstsq(A, Ls[1:n], rcond=None)[0]; print("L* = %.7f theta + %.3e theta^3 + %.2e theta^5  (theta<0.6)" % tuple(cf))
A2 = np.vstack([th[1:n]**2, th[1:n]**4]).T
cf2 = np.linalg.lstsq(A2, 2-a[1:n]-(2-a[0]), rcond=None)[0]; print("2-a = %.7f + %.5f theta^2 + %.4f theta^4" % (2-a[0], cf2[0], cf2[1]))
cf3 = np.linalg.lstsq(A2, b[1:n]-b[0], rcond=None)[0]; print("b = %.7f + %.5f theta^2 + %.4f theta^4" % (b[0], cf3[0], cf3[1]))
cf4 = np.linalg.lstsq(A2, 2-c[1:n], rcond=None)[0]; print("2-c = %.7f theta^2 + %.5f theta^4   => phi_v/theta -> %.6f" % (cf4[0], cf4[1], np.sqrt(cf4[0])))

# helper: orbit at prescribed theta
E0 = R[0]['E']; fixed = dict(m=np.ones(3))
def at(theta, h=0.01):
    i = int(np.argmin(np.abs(th-theta)))
    Y = np.concatenate([R[i]['x'], [R[i]['T'], theta]])
    # predictor from neighbouring records (secant)
    j = i+1 if i+1 < len(R) else i-1
    Yi = np.concatenate([R[i]['x'], [R[i]['T'], th[i]]]); Yj = np.concatenate([R[j]['x'], [R[j]['T'], th[j]]])
    Y = Yi + (Yj-Yi)*(theta-th[i])/(th[j]-th[i]); Y[13] = theta
    Y, nrm, aux, J, ok = C.correct(Y, 'theta', fixed, E0, h)
    assert ok, (theta, nrm)
    return C.record(Y, 'theta', fixed, aux, nrm)
# period doubling b = -2
i = np.where((b[:-1]+2)*(b[1:]+2) < 0)[0]
for ii in i:
    tpd = brentq(lambda t: at(t)['b'][0]+2, th[ii], th[ii+1], xtol=1e-10)
    r = at(tpd); r2 = at(tpd, h=0.005)
    print(f"PERIOD DOUBLING b=-2 at theta = {tpd:.8f} ({np.degrees(tpd):.4f} deg; theta/2pi = {tpd/2/np.pi:.6f}), T* = {r['Ts']:.8f}, L* = {r['Ls']:.8f}, a = {r['a'][0]:.6f}, c = {r['c']:.6f}, rmin = {r['rmin']:.5f}; h/2 check: b+2 = {r2['b'][0]+2:.1e}")
    for dth in (-1e-3, 1e-3):
        q = at(tpd+dth); print(f"     theta = pd{dth:+.0e}: b = {q['b'][0]:.8f}")
# other crossings
for nm, arr in (('a-2', a-2), ('a+2', a+2), ('b-2', b-2), ('c-2 (theta>0.1)', np.where(th > 0.1, c-2, -1)), ('c+2', c+2)):
    ii = np.where(arr[:-1]*arr[1:] < 0)[0]; print(f"sign changes of {nm}: {[(round(th[j],4), round(th[j+1],4)) for j in ii]};  min |{nm}| on grid = {np.abs(arr[1:]).min():.3e} at theta = {th[1:][np.argmin(np.abs(arr[1:]))]:.4f}")
# vertical index near phi_v = pi
j = int(np.argmin(c)); print("grid minimum of c:", c[j], "at theta", th[j])
from scipy.optimize import minimize_scalar
f = lambda t: at(t)['c']
res = minimize_scalar(f, bracket=(th[j-1], th[j], th[j+1]), tol=1e-12)
r = at(res.x); r2 = at(res.x, h=0.005)
print(f"VERTICAL: min c = -2 {r['c']+2:+.3e} at theta = {res.x:.7f} (h/2: {r2['c']+2:+.3e});  L* = {r['Ls']:.6f}")
for dth in (-0.02, -0.01, -0.003, -0.001, 0, 0.001, 0.003, 0.01, 0.02):
    q = at(res.x+dth); print(f"     theta = {res.x+dth:.5f}: c+2 = {q['c']+2:+.4e}   (c+2)/dtheta^2 = {(q['c']+2)/dth**2 if dth else float('nan'):.5f}")
# unwrapped vertical rotation phi_v(theta)
phi = np.arccos(np.clip(c/2, -1, 1)); phi = np.where(th > res.x, 2*np.pi-phi, phi)
print("phi_v/theta along the family:", ' '.join(f"{t:.2f}:{p/t:.5f}" for t, p in list(zip(th, phi))[3::8]))
print("table: theta, T*, L*, a, b, c, rmin")
for r in R[::6]+[R[-1]]:
    print(f"  {r['theta']:.5f} {r['Ts']:.8f} {r['Ls']:+.7f} {r['a'][0]:+.6f} {r['b'][0]:+.6f} {r['c']:+.6f} {r['rmin']:.4f}")
