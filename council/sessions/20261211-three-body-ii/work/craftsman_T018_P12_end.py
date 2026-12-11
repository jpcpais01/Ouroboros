"""CRAFTSMAN T018: the end of the long-axis family of the eight: does it reach Lagrange's equilateral solution at theta = 2 pi?
Lagrange (equal masses): T* = 2 pi (3/2)^{3/2}/sqrt 3 = 6.66432441, |L*| = 3/sqrt 2 = 2.12132034."""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T018_spatial as S
from scipy.integrate import solve_ivp
m = np.ones(3)
R = [json.loads(l) for l in open(os.path.join(here, 'craftsman_T018_spatial_long.jsonl'))]
R = [r for r in R if r['theta'] < 6.28]
z8, T8 = S.eight(); E0 = S.energy(z8, m)
J = S.angmom(np.array(R[3]['z']), m); n = J/np.linalg.norm(J)*np.sign(R[3]['Ls'])
TL = 2*np.pi*1.5**1.5/np.sqrt(3); LL = 3/np.sqrt(2)
def shape(z, tau):
    s = solve_ivp(lambda t, y: S.field(y, m), (0, tau), z, method='DOP853', rtol=1e-11, atol=1e-13, t_eval=np.linspace(0, tau, 400))
    q = s.y[:9].T.reshape(-1, 3, 3); d = np.stack([np.linalg.norm(q[:, i]-q[:, j], axis=1) for i, j in S.PAIRS], 1)
    zc = (q@n)                                    # heights along the rotation axis
    return d.max(1).max()/d.min(1).min(), np.abs(zc).max(), (d.max(1)/d.min(1)).max()
za, zb = np.array(R[-2]['z']), np.array(R[-1]['z']); ta, tb = R[-2]['theta'], R[-1]['theta']; Ta, Tb = R[-2]['tau'], R[-1]['tau']
print('theta        2pi-theta    T*            T*-T*_L       L*           |L*|-3/sqrt2   max r/min r (whole period)  max|height|  res')
for r in R[-6:]:
    sh = shape(np.array(r['z']), r['tau'])
    print('%.6f   %.2e   %.8f   %+.3e   %.7f   %+.3e   %.5f   %.5f   %.0e' % (r['theta'], 2*np.pi-r['theta'], r['Ts'], r['Ts']-TL, r['Ls'], abs(r['Ls'])-LL, sh[0], sh[1], r['res']))
for th in (6.2800, 6.2820, 6.2830):
    zp = zb+(zb-za)*(th-tb)/(tb-ta); Tp = Tb+(Tb-Ta)*(th-tb)/(tb-ta)
    z, tau, res, M = S.newton(zp, Tp, n, th, m, E0, itmax=20)
    if res > 1e-9: print('newton failed at', th, res); break
    Jv = S.angmom(z, m); E = S.energy(z, m); Ts = tau*abs(E)**1.5; Ls = float(Jv@n)*abs(E)**0.5; sh = shape(z, tau)
    print('%.6f   %.2e   %.8f   %+.3e   %.7f   %+.3e   %.5f   %.5f   %.0e' % (th, 2*np.pi-th, Ts, Ts-TL, Ls, abs(Ls)-LL, sh[0], sh[1], res))
    za, zb, ta, tb, Ta, Tb = zb, z, tb, th, Tb, tau
