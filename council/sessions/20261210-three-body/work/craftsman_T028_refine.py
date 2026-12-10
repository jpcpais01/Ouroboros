# CRAFTSMAN T028: independent double-precision check of the catalogue periods of the orbits that beat the eight's
# T*/n_s.  Euler ansatz q=(-1,0),(1,0),(0,0), v1=v2=(vx,vy), v3=-2v.  Keep vx fixed, Gauss-Newton on (vy,T) for the
# full-period return y(T)=y0 (12 residuals, finite-difference Jacobian), DOP853 rtol=atol=1e-13.  Report T* = T|E|^{3/2}.
# usage: python3 craftsman_T028_refine.py
import numpy as np, csv, sys
from scipy.integrate import solve_ivp
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from craftsman_T018_syzygy_times import make_rhs
W = __file__.rsplit('/', 1)[0]
rhs = make_rhs((1, 1, 1))
def y0f(vx, vy): return np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float)
def flow(vx, vy, T):
    return solve_ivp(rhs, (0, T), y0f(vx, vy), method='DOP853', rtol=1e-13, atol=1e-13).y[:, -1]
def res(vx, vy, T): return flow(vx, vy, T) - y0f(vx, vy)
def refine(vx, vy, T, it=6):
    for k in range(it):
        r = res(vx, vy, T); h1, h2 = 1e-7, 1e-7*T
        J = np.stack([(res(vx, vy+h1, T)-r)/h1, (res(vx, vy, T+h2)-r)/h2], 1)
        d = np.linalg.lstsq(J, -r, rcond=None)[0]; vy += d[0]; T += d[1]
        if np.linalg.norm(d) < 1e-14: break
    return vy, T, np.linalg.norm(res(vx, vy, T))
def tstar(vx, vy, T): return T*(2.5-3*(vx*vx+vy*vy))**1.5
if __name__ == '__main__':
    C = {('sat', r['N']): r for r in csv.DictReader(open(W + '/data/sofia_sat821.csv'))}
    C.update({('chor', r['N']): r for r in csv.DictReader(open(W + '/data/sofia_chor462.csv'))})
    T8 = None
    todo = [('sat', '1'), ('sat', '2'), ('sat', '607'), ('sat', '694'), ('sat', '424'), ('chor', '313'), ('chor', '370')]
    for key in todo:
        r = C[key]; vx, vy, T = float(r['vx']), float(r['vy']), float(r['T']); k = int(r['k'])
        e0 = np.linalg.norm(res(vx, vy, T))
        vy2, T2, e1 = refine(vx, vy, T)
        ts = tstar(vx, vy2, T2)
        if key == ('sat', '1'): T8 = ts
        print(f"{key[0]}{key[1]:>4} k={k:3d} catalogue T*={float(r['Tstar']):.12f}  return err {e0:.1e} -> refined {e1:.1e}; "
              f"dvy={vy2-vy:.1e} dT={T2-T:.1e}  T*={ts:.12f}  T*/(k T*_8)-1 = {ts/(k*T8)-1:+.3e}", flush=True)
