"""Every R-symmetric periodic orbit meets Fix(R) twice per period (t=0 and t=T/2). Normalize the T/2 point back to the
Suvakov slice (rotate+scale so x1=(-1,0),x2=(1,0)) and report its (p1,p2): a catalog 'twin' of the same orbit."""
import numpy as np
from skeptic_T0xx_symmetry import ORBITS, rhs
from scipy.integrate import solve_ivp
def twin(p1, p2, T):
    y0 = np.array([-1, 0, 1, 0, 0, 0, p1, p2, p1, p2, -2*p1, -2*p2], float)
    s = solve_ivp(rhs, (0, T/2), y0, method='DOP853', rtol=1e-13, atol=1e-13)
    y = s.y[:, -1]; q = y[:6].reshape(3, 2); v = y[6:].reshape(3, 2)
    d = q[1]-q[0]; lam = np.linalg.norm(d)/2; c, sn = d/np.linalg.norm(d)
    Rm = np.array([[c, sn], [-sn, c]])           # rotate d onto +x
    vv = (Rm @ v[0]) * np.sqrt(lam)              # q->q/lam, t->t/lam^{3/2}: v -> v*lam^{1/2}
    return vv, T/lam**1.5
for name, (p1, p2, T) in ORBITS.items():
    (a, b), Tn = twin(p1, p2, T)
    # (p1,p2) and (-p1,-p2), (p1,-p2) etc. are related by time reversal / reflection; report canonical |.|
    print(f'{name:13s} slice point ({p1:.6f},{p2:.6f})  twin point ({a:+.6f},{b:+.6f})  twin period {Tn:.6f}')
