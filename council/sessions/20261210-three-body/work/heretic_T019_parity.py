# HERETIC T019 (D): mechanism of the even/odd digit pattern.  Integrate stutter-free Euler orbits with long turn runs,
# locate every syzygy, and inside each binary episode (maximal block x y x y ... of alternating middle bodies) record
# the inter-syzygy intervals, the binary separation at each syzygy, and the binary's Kepler elements (e, E_b).
import sys, json, numpy as np
from scipy.integrate import solve_ivp
from multiprocessing import Pool
from heretic_T019_common import *
I, J = np.array([0, 0, 1]), np.array([1, 2, 2])
def rhs(t, y):
    q = y[:6].reshape(3, 2); d = q[J]-q[I]; r3 = (d[:, 0]**2+d[:, 1]**2)**1.5; f = d/r3[:, None]
    a = np.empty((3, 2)); a[0] = f[0]+f[1]; a[1] = -f[0]+f[2]; a[2] = -f[1]-f[2]
    return np.concatenate([y[6:], a.ravel()])
def area(t, y):
    q = y[:6].reshape(3, 2); u = q[1]-q[0]; w = q[2]-q[0]; return u[0]*w[1]-u[1]*w[0]
def middle(y):
    q = y[:6].reshape(3, 2); c = q.mean(0); d = q-c; e = d[np.argmax((d**2).sum(1))]; s = d@e
    return int(np.argsort(s)[1])+1
def binary(y, pair):
    i, j = sorted(pair); i -= 1; j -= 1
    q = y[:6].reshape(3, 2); v = y[6:].reshape(3, 2); r = q[j]-q[i]; w = v[j]-v[i]
    Eb = 0.25*(w@w) - 1/np.linalg.norm(r)      # reduced mass 1/2, G m_i m_j = 1
    h = r[0]*w[1]-r[1]*w[0]; mu = 2.0          # relative Kepler: mu = m_i+m_j
    ecc = np.sqrt(max(0, 1 + 2*(0.5*(w@w) - mu/np.linalg.norm(r))*h*h/mu**2))
    return float(np.linalg.norm(r)), float(Eb), float(ecc)
def run(args):
    vx, vy, T, Ts = args
    y0 = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float)
    E = 0.5*6*(vx*vx+vy*vy) - 2.5; s = abs(E)
    sol = solve_ivp(rhs, (0, T), y0, method='DOP853', rtol=1e-12, atol=1e-12, events=area, dense_output=True)
    err = float(np.linalg.norm(sol.y[:, -1]-y0))
    ts = [0.0] + [float(t) for t in sol.t_events[0] if 1e-7*T < t < T*(1-1e-7)]
    ys = [y0] + [y for t, y in zip(sol.t_events[0], sol.y_events[0]) if 1e-7*T < t < T*(1-1e-7)]
    mids = [middle(y) for y in ys]
    return dict(T=T, Ts=Ts, absE=s, err=err, t=[t*s**1.5 for t in ts], mids=mids, ys=[list(map(float, y)) for y in ys])
if __name__ == '__main__':
    eu = [r for r in load_euler() if r['nst'] == 0]
    sel = []
    for r in eu:
        d = digits(r['s'])
        if d and max(a for a, p in d) >= 5: sel.append(r)
    sel.sort(key=lambda r: r['Ts']); sel = sel[::max(1, len(sel)//int(sys.argv[1]))]
    with Pool(4) as p: out = p.map(run, [(r['vx'], r['vy'], r['T'], r['Ts']) for r in sel], chunksize=1)
    json.dump(out, open(W + '/data/heretic_T019_parity.bin', 'w'))
    print('integrated', len(out), 'closure err median %.1e max %.1e' % (np.median([o['err'] for o in out]), max(o['err'] for o in out)))
