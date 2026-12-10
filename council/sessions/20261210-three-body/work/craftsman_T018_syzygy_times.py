# CRAFTSMAN T018 breakout B2(i): per-syzygy return times along Li-Liao 2017 equal-mass orbits.
# (the large per-orbit outputs are written as JSON with a .bin extension so that git ignores them; regenerate by re-running)
# Integrate each orbit over HALF a period (DOP853, rtol=atol=1e-13) and reflect with the reversor
#   q_i(T-t) = -q_{pi(i)}(t), pi=(12)   (Architect Lemma 1 / Skeptic Lemma A),
# so the syzygy at time t with body s in the middle is mirrored at T-t with body pi(s) in the middle.
# Quality check: at t=T/2 the state must be in Fix(R): q3=0, q1=-q2, v1=v2  (mismatch printed as 'fix_err').
# Output: work/data/craftsman_T018_syztimes.bin (per orbit: syzygy times, middle bodies, |E|).
import csv, json, sys, numpy as np
from scipy.integrate import solve_ivp
from multiprocessing import Pool
W = __file__.rsplit('/', 1)[0]
rows = list(csv.DictReader(open(W + '/data/liao2017_equal_mass.csv')))
I, J = np.array([0, 0, 1]), np.array([1, 2, 2])
def make_rhs(m):
    m = np.asarray(m, float)
    def rhs(t, y):
        q = y[:6].reshape(3, 2)
        d = q[J] - q[I]                      # r_j - r_i for pairs (0,1),(0,2),(1,2)
        r3 = (d[:, 0]**2 + d[:, 1]**2)**1.5
        f = d / r3[:, None]
        a = np.empty((3, 2))
        a[0] = m[1]*f[0] + m[2]*f[1]
        a[1] = -m[0]*f[0] + m[2]*f[2]
        a[2] = -m[0]*f[1] - m[1]*f[2]
        return np.concatenate([y[6:], a.ravel()])
    return rhs
def area(t, y):
    q = y[:6].reshape(3, 2); u = q[1]-q[0]; w = q[2]-q[0]
    return u[0]*w[1]-u[1]*w[0]
def middle(y):
    q = y[:6].reshape(3, 2); c = q.mean(0); d = q-c
    e = d[np.argmax((d**2).sum(1))]; s = d @ e
    return int(np.argsort(s)[1]) + 1
def run(args):
    key, v1, v2, T, m3 = args
    m = (1.0, 1.0, m3)
    y0 = np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1/m3, -2*v2/m3], float)
    K = 0.5*(2*(v1*v1+v2*v2) + m3*4*(v1*v1+v2*v2)/m3**2)
    U = -(1/2 + m3 + m3)
    E = K + U
    sol = solve_ivp(make_rhs(m), (0, T/2), y0, method='DOP853', rtol=1e-13, atol=1e-13, events=area)
    yh = sol.y[:, -1]; q = yh[:6].reshape(3, 2); v = yh[6:].reshape(3, 2)
    fix_err = float(np.linalg.norm(q[2]) + np.linalg.norm(q[0]+q[1]) + np.linalg.norm(v[0]-v[1]))
    eps = 1e-8*T
    ev = [(float(t), middle(y)) for t, y in zip(sol.t_events[0], sol.y_events[0]) if eps < t < T/2-eps]
    sw = {1: 2, 2: 1, 3: 3}
    times = [0.0] + [t for t, s in ev] + [T/2] + [T-t for t, s in ev[::-1]]
    mids = [3] + [s for t, s in ev] + [3] + [sw[s] for t, s in ev[::-1]]
    return dict(key=key, T=T, E=E, fix_err=fix_err, times=times, mids=mids, nfev=int(sol.nfev))
if __name__ == '__main__':
    jobs = [(r['cls']+'_'+r['n'], float(r['v1']), float(r['v2']), float(r['T']), 1.0) for r in rows]
    if len(sys.argv) > 1: jobs = jobs[:int(sys.argv[1])]
    with Pool(4) as p:
        out = p.map(run, jobs, chunksize=1)
    json.dump(out, open(W + '/data/craftsman_T018_syztimes.bin', 'w'))
    fe = np.array([o['fix_err'] for o in out])
    print('orbits', len(out), 'fix_err median %.1e, 90%% %.1e, max %.1e' % (np.median(fe), np.quantile(fe, .9), fe.max()))
