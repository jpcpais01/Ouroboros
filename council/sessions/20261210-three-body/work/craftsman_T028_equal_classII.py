# CRAFTSMAN T028: do the equal-mass Li-Liao II.A / II.B orbits (word has a half-period symmetry) carry the dynamical
# half-period symmetry X(T/2) = g X(0)?  Same test as craftsman_T028_unequal_halfperiod.run, masses (1,1,1);
# all relabellings in S3 allowed (equal masses).  I.A/I.B samples as controls.
import csv, sys
from multiprocessing import Pool
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np, itertools
from scipy.integrate import solve_ivp
from craftsman_T018_syzygy_times import make_rhs
def run(args):            # as craftsman_T028_unequal_halfperiod.run, but all relabellings in S3 (equal masses)
    key, m3, vx, vy, T = args
    y0 = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy])
    y = solve_ivp(make_rhs((1, 1, 1)), (0, T/2), y0, method='DOP853', rtol=1e-12, atol=1e-12).y[:, -1]
    yF = solve_ivp(make_rhs((1, 1, 1)), (T/2, T), y, method='DOP853', rtol=1e-12, atol=1e-12).y[:, -1]
    q0, v0 = y0[:6].reshape(3, 2), y0[6:].reshape(3, 2); q, v = y[:6].reshape(3, 2), y[6:].reshape(3, 2)
    best = []
    for p in itertools.permutations(range(3)):
        p = list(p); a = q0[p][1]-q0[p][0]; b = q[1]-q[0]
        for det in (1, -1):
            F = np.diag([1, det]); a2 = F @ a
            th = np.arctan2(b[1], b[0]) - np.arctan2(a2[1], a2[0]); Rm = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]) @ F
            res = np.linalg.norm(q - (Rm @ q0[p].T).T) + np.linalg.norm(v - (Rm @ v0[p].T).T)
            best.append((res, str(tuple(i+1 for i in p)), det))
    best.sort()
    return key, best[0], best[1][0], float(np.linalg.norm(yF - y0))
W = __file__.rsplit('/', 1)[0]
if __name__ == '__main__':
    R = [r for r in csv.DictReader(open(W + '/data/liao2017_equal_mass.csv'))
         if r['cls'] in ('II.A', 'II.B') or (r['cls'] in ('I.A', 'I.B') and int(r['n']) <= 6)]
    jobs = [(f"{r['cls']}_{r['n']}", 1.0, float(r['v1']), float(r['v2']), float(r['T'])) for r in R]
    with Pool(4) as P: out = P.map(run, jobs, chunksize=1)
    for k, b, b2, cl in out:
        print(f"  {k:8s} best g=({b[1]},det{b[2]:+d}) residual {b[0]:.2e}  next {b2:.2e}  closure(T) {cl:.2e}")
