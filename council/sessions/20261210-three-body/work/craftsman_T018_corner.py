# CRAFTSMAN T018: a better section. Each edge (syzygy x -> syzygy y, x != y) cuts the corner c_xy of a shape-sphere
# hemisphere (the binary collision of bodies x and y). Define the corner time t_c(i) = argmin over [t_i, t_{i+1}]
# of the shape-sphere quantity rho = r_xy^2 / I  (I = sum_j |q_j - c|^2, scale invariant), and the corner depth
# rho_min. Then the per-SYZYGY time  sigma_i = (t_c(i) - t_c(i-1)) |E|^{3/2}  (corner to corner, exactly one syzygy
# inside) sums exactly to T*. Test whether sigma_i is a function of the local pattern (pass/turn + neighbours).
# Integration: as craftsman_T018_syzygy_times.py (half period + reversor), dense output.
import json, sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
from multiprocessing import Pool
W = __file__.rsplit('/', 1)[0]; sys.path.insert(0, W)
from craftsman_T018_syzygy_times import make_rhs, area, middle
from craftsman_T018_analyze_times import reduce_with_times, canon
from heretic_T0xx_syzygy import syz as word2syz
import csv
rows = {r['cls']+'_'+r['n']: r for r in csv.DictReader(open(W + '/data/liao2017_equal_mass.csv'))}
def run(key):
    r = rows[key]; v1, v2, T = float(r['v1']), float(r['v2']), float(r['T'])
    y0 = np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1, -2*v2], float)
    E = 3*(v1*v1+v2*v2) - 2.5
    sol = solve_ivp(make_rhs((1, 1, 1)), (0, T/2), y0, method='DOP853', rtol=1e-13, atol=1e-13, events=area, dense_output=True)
    yh = sol.y[:, -1]; q = yh[:6].reshape(3, 2); v = yh[6:].reshape(3, 2)
    fix_err = float(np.linalg.norm(q[2]) + np.linalg.norm(q[0]+q[1]) + np.linalg.norm(v[0]-v[1]))
    if fix_err > 1e-4: return None
    def state(t):  # full-period state via the reversor
        if t <= T/2: return sol.sol(t)
        y = sol.sol(T - t); q = y[:6].reshape(3, 2); v = y[6:].reshape(3, 2)
        return np.concatenate([(-q[[1, 0, 2]]).ravel(), (v[[1, 0, 2]]).ravel()])
    eps = 1e-8*T
    ev = [(float(t), middle(y)) for t, y in zip(sol.t_events[0], sol.y_events[0]) if eps < t < T/2-eps]
    sw = {1: 2, 2: 1, 3: 3}
    times = [0.0] + [t for t, s in ev] + [T/2] + [T-t for t, s in ev[::-1]]
    mids = [3] + [s for t, s in ev] + [3] + [sw[s] for t, s in ev[::-1]]
    red = reduce_with_times(times, mids, T)
    s = [m for t, m in red]
    if canon(s) != canon(word2syz(r['word'], 'P')): return None
    n = len(red); tc = []; depth = []
    for i in range(n):
        ta, x = red[i]; tb, y = red[(i+1) % n]
        if tb <= ta: tb += T
        def rho(t):
            yy = state(t % T); qq = yy[:6].reshape(3, 2); c = qq.mean(0)
            return np.sum((qq[x-1]-qq[y-1])**2) / np.sum((qq-c)**2)
        grid = np.linspace(ta, tb, 41); vals = [rho(t) for t in grid]; k = int(np.argmin(vals))
        lo, hi = grid[max(k-1, 0)], grid[min(k+1, 40)]
        res = minimize_scalar(rho, bounds=(lo, hi), method='bounded', options={'xatol': 1e-10*T})
        tc.append(res.x); depth.append(float(res.fun))
    return dict(key=key, T=T, E=E, s=s, t=[t for t, m in red], tc=tc, depth=depth)
if __name__ == '__main__':
    data = json.load(open(W + '/data/craftsman_T018_syztimes.bin'))
    keys = [o['key'] for o in data if o['fix_err'] <= 1e-4]
    with Pool(4) as p: out = [o for o in p.map(run, keys, chunksize=2) if o]
    json.dump(out, open(W + '/data/craftsman_T018_corner.bin', 'w'))
    print('orbits with corner times:', len(out))
