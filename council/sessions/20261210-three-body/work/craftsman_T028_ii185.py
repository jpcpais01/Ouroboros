# CRAFTSMAN T028 (b-iii): are Li-Liao II.C 185 and II.C 248 one orbit?
# Both start in the Euler ansatz (body 3 in the middle).  A reversible orbit with reversor q_i(T-t)=-q_{(12)i}(t)
# meets Fix(R) = {q3=0, q1=-q2, v1=v2} twice per minimal period, at t=0 and t=T/2.  So: integrate 248 to T_248/2,
# rotate/scale its state back to the ansatz normal form (q1=(-1,0), q2=(1,0)), read off (vx,vy) and compare with
# 185's catalogue (vx,vy) (up to the reflections vy->-vy, vx->-vx that are symmetries of the ansatz).  Also
# integrate 185 to T_185/4 (half of its minimal period T_185/2) and normalize the same way -> should give 248.
# usage: python3 craftsman_T028_ii185.py
import numpy as np, csv, sys
from scipy.integrate import solve_ivp
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from craftsman_T018_syzygy_times import make_rhs
W = __file__.rsplit('/', 1)[0]
rows = {(r['cls'], r['n']): r for r in csv.DictReader(open(W + '/data/liao2017_equal_mass.csv'))}
rhs = make_rhs((1, 1, 1))
def y0f(vx, vy): return np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float)
def normal_form(y):
    q = y[:6].reshape(3, 2); v = y[6:].reshape(3, 2)
    fix = np.linalg.norm(q[2]) + np.linalg.norm(q[0]+q[1]) + np.linalg.norm(v[0]-v[1])
    d = q[1]-q[0]; lam = np.linalg.norm(d)/2; c, s = d/np.linalg.norm(d)
    Rm = np.array([[c, s], [-s, c]])             # rotate q2-q1 onto +x
    vv = (Rm @ v[0]) * np.sqrt(lam)             # q -> q/lam  =>  v -> v*sqrt(lam)
    return vv, fix, lam
def Tstar(vx, vy, T): return T*(2.5-3*(vx*vx+vy*vy))**1.5
for a, b, frac in ((('II.C', '248'), ('II.C', '185'), 0.5), (('II.C', '185'), ('II.C', '248'), 0.25)):
    ra, rb = rows[a], rows[b]
    vx, vy, T = float(ra['v1']), float(ra['v2']), float(ra['T'])
    sol = solve_ivp(rhs, (0, frac*T), y0f(vx, vy), method='DOP853', rtol=1e-13, atol=1e-13)
    vv, fix, lam = normal_form(sol.y[:, -1])
    tgt = np.array([float(rb['v1']), float(rb['v2'])])
    cands = {'(vx,vy)': vv, '(vx,-vy)': vv*[1, -1], '(-vx,vy)': vv*[-1, 1], '(-vx,-vy)': -vv}
    best = min(cands, key=lambda k: np.linalg.norm(cands[k]-tgt))
    print(f"{a[1]} integrated to {frac}*T={frac*T:.4f}: Fix(R) residual {fix:.2e}; normal-form v = ({vv[0]:.10f},{vv[1]:.10f})")
    print(f"   best match to {b[1]} catalogue ({tgt[0]:.10f},{tgt[1]:.10f}) via {best}: |dv| = {np.linalg.norm(cands[best]-tgt):.2e}")
    print(f"   T*({a[1]}) = {Tstar(vx, vy, T):.6f} ; T*({b[1]}) = {Tstar(*tgt, float(rb['T'])):.6f}; ratio {Tstar(*tgt, float(rb['T']))/Tstar(vx, vy, T):.8f}")
# (A Gauss-Newton refinement with vx fixed did not converge for these long unstable orbits: residual stayed ~1e-4,
#  so the comparison is at catalogue accuracy: closure errors 1.3e-5 (185) and 1.3e-4 (248), Architect T020.)
