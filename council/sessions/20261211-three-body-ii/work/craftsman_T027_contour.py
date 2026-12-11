"""CRAFTSMAN T027: the in-plane tumbling tensor in HERETIC's CONTOUR form (T025, Lemma 2),
        B = int_0^T I_par(t + i eta)^{-1} dt ,     I_par = sum m_i (|q_i|^2 1 - q_i q_i^T)   (in-plane inertia tensor),
by integrating Newton's equations in complex time (DOP853, complex state), for the catalogue orbits already treated by
craftsman_T027_tumble_census (their polished initial conditions are read from the .jsonl), and its comparison with the MONODROMY form
(bordered system on the 18x18 tangent map of the regularised integrator).  Two values of eta per orbit (eta, eta/2), with
eta = 0.2 rmin^(3/2) (two-body estimate of the strip: 0.67 rmin^(3/2); 0.35 rmin^(3/2) already stalls on the eight): the strip of analyticity is limited by the complex collision times of the closest approach.
usage: python3 craftsman_T027_contour.py <pool,pool,...> [rmin_min] [Tmax] [nproc]"""
import numpy as np, sys, os, json, time
from scipy.integrate import solve_ivp
here = os.path.dirname(os.path.abspath(__file__))
I_, J_ = np.array([0, 0, 1]), np.array([1, 2, 2])
def rhs(t, y, m, dirn):
    q = y[:6].reshape(3, 2); d = q[J_]-q[I_]; r2 = d[:, 0]*d[:, 0]+d[:, 1]*d[:, 1]; f = d/(r2*np.sqrt(r2))[:, None]
    a = np.zeros((3, 2), complex)
    a[0] = m[1]*f[0]+m[2]*f[1]; a[1] = -m[0]*f[0]+m[2]*f[2]; a[2] = -m[0]*f[1]-m[1]*f[2]
    out = np.empty(len(y), complex); out[:6] = y[6:12]; out[6:12] = a.ravel()
    if len(y) > 12:
        G = (m[:, None, None]*q[:, :, None]*q[:, None, :]).sum(0); Ip = np.trace(G)*np.eye(2)-G
        det = Ip[0, 0]*Ip[1, 1]-Ip[0, 1]*Ip[1, 0]
        out[12:] = np.array([Ip[1, 1], -Ip[0, 1], -Ip[1, 0], Ip[0, 0]])/det
    return dirn*out
def Bcontour(x12, T, m, eta, rtol=1e-12):
    y0 = np.asarray(x12, complex)
    up = solve_ivp(rhs, [0, abs(eta)], y0, args=(m, 1j*np.sign(eta)), method='DOP853', rtol=rtol, atol=rtol*1e-2)
    y1 = up.y[:, -1]
    s = solve_ivp(rhs, [0, T], np.concatenate([y1, np.zeros(4, complex)]), args=(m, 1.0), method='DOP853', rtol=rtol, atol=rtol*1e-2)
    return s.y[12:, -1].reshape(2, 2), np.abs(s.y[:12, -1]-y1).max(), s.nfev
def work(r):
    t0 = time.time(); m = np.array(r['m']); z = np.array(r['z0']); x12 = np.concatenate([z[:9].reshape(3, 3)[:, :2].ravel(), z[9:].reshape(3, 3)[:, :2].ravel()])
    sE = np.sqrt(abs(r['E'])); eta = 0.2*r['rmin']**1.5*np.sqrt(2/(m.sum()*2/3))
    import signal
    def _al(*a): raise TimeoutError('120 s')
    signal.signal(signal.SIGALRM, _al); signal.alarm(120)
    try:
        B1, c1, n1 = Bcontour(x12, r['T'], m, eta, 1e-12); B2, c2, n2 = Bcontour(x12, r['T'], m, eta/2, 1e-12); B3, c3, n3 = Bcontour(x12, r['T'], m, -eta/2, 1e-12)
    except Exception as e:
        signal.alarm(0); return dict(key=r['key'], fail=repr(e))
    signal.alarm(0)
    Bm = np.array(r['Bfull'])[:2, :2]; Bc = B1.real/sE; sc = np.abs(Bm).max()
    wc = np.linalg.eigvalsh(0.5*(Bc+Bc.T)); wm = np.linalg.eigvalsh(0.5*(Bm+Bm.T))
    return dict(key=r['key'], T=r['T'], rmin=r['rmin'], eta=eta, clo=float(max(c1, c2)), imB=float(np.abs(B1.imag).max()/sE/sc), asym=float(abs(Bc[0, 1]-Bc[1, 0])/sc),
                d_eta=float(np.abs(B1-B2).max()/sE/sc), d_sign=float(np.abs(B3-B2).max()/sE/sc), d_mono=float(np.abs(Bc-Bm).max()/sc), bc=wc.tolist(), bm=wm.tolist(), nfev=n1, sec=time.time()-t0)
if __name__ == '__main__':
    from multiprocessing import Pool
    pools = sys.argv[1].split(','); rmin_min = float(sys.argv[2]) if len(sys.argv) > 2 else 0.03; Tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 70
    nproc = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    fn = os.path.join(here, 'craftsman_T027_contour.jsonl'); done = {json.loads(l)['key'] for l in open(fn)} if os.path.exists(fn) else set()
    R = []
    for pool in pools: R += [json.loads(l) for l in open(os.path.join(here, f'craftsman_T027_tumble_{pool}.jsonl'))]
    R = sorted([r for r in R if 'fail' not in r and r['rmin'] >= rmin_min and r['T'] <= Tmax and r['key'] not in done], key=lambda r: r['T'])
    f = open(fn, 'a'); print(len(R), 'orbits', flush=True)
    print('key | T | rmin | eta | closure on the shifted line | max|Im B| | asym | |B(eta)-B(eta/2)| | |B(-eta/2)-B(eta/2)| | |B_contour - B_monodromy| (relative to |B|) | b*_1 b*_2 (contour) | b*_1 b*_2 (monodromy)')
    with Pool(nproc) as p:
        for o in p.imap_unordered(work, R):
            f.write(json.dumps(o)+'\n'); f.flush()
            if 'fail' in o: print(o['key'], 'FAIL', o['fail'], flush=True); continue
            print('%-14s T=%7.3f rmin=%.4f eta=%.2e clo=%.0e Im=%.0e asym=%.0e d_eta=%.1e d_sign=%.1e d_mono=%.1e | %+.8f %+.8f | %+.8f %+.8f  (%.0fs)' % (
                o['key'], o['T'], o['rmin'], o['eta'], o['clo'], o['imB'], o['asym'], o['d_eta'], o['d_sign'], o['d_mono'], o['bc'][0], o['bc'][1], o['bm'][0], o['bm'][1], o['sec']), flush=True)
