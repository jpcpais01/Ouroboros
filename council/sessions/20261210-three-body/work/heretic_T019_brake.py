# HERETIC T019 (E3): are stutters (backtracking syzygies) produced near zero-velocity (brake) turning points?
# For stutter / stutter-free / trivial-class Euler orbits: min over the orbit of K/|E| (K = kinetic energy; brake = 0),
# and at each removed (stutter) syzygy pair, K/|E| at the moment of the backtrack.
import numpy as np, random
from scipy.integrate import solve_ivp
from multiprocessing import Pool
from heretic_T019_common import *
from heretic_T019_parity import rhs, area, middle
def run(args):
    vx, vy, T = args
    y0 = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float); E = 3*(vx*vx+vy*vy) - 2.5
    sol = solve_ivp(rhs, (0, T/2), y0, method='DOP853', rtol=1e-12, atol=1e-12, dense_output=True, events=area)
    tt = np.linspace(0, T/2, 20000); Y = sol.sol(tt); K = 0.5*(Y[6:]**2).sum(0)
    q = Y[:6].reshape(3, 2, -1); c = q.mean(0); I = ((q-c)**2).sum((0, 1))
    return float(K.min()/abs(E)), float(I.max()*abs(E)**2)
if __name__ == '__main__':
    eu = load_euler(); random.seed(3)
    triv = [r for r in eu if len(r['s']) == 0]
    st = random.sample([r for r in eu if r['nst'] > 0 and len(r['s'])], 40)
    sf = random.sample([r for r in eu if r['nst'] == 0], 40)
    with Pool(4) as p:
        res = {nm: p.map(run, [(r['vx'], r['vy'], r['T']) for r in L]) for nm, L in [('trivial class', triv), ('with stutters', st), ('stutter-free', sf)]}
    for nm, R in res.items():
        R = np.array(R); print(f'{nm:15s} N={len(R):3d}  min K/|E| over orbit: median {np.median(R[:,0]):.2e}  (10%-90%: {np.quantile(R[:,0],.1):.1e} - {np.quantile(R[:,0],.9):.1e});  max I|E|^2 median {np.median(R[:,1]):.2f}')
