"""CRAFTSMAN T013: Floquet census.  For every catalogue orbit (Sofia satellites 821, Sofia choreographies 462,
Li-Liao 2017 equal masses 695, Li-Jing-Liao 2018 unequal masses 1347; all L = 0, Suvakov initial conditions) compute the
monodromy with the tangent map (craftsman_T013_var.c) and the two reduced planar stability indices a, b.
Protocol per orbit: (1) h0 = 0.01, halved (down to 0.00125) until the relative symplectic defect of M is < 1e-9;
(2) only if the orbit is marginal (| max(|a|,|b|) - 2 | < 1e-2) and does not close to 1e-10: Newton-polish it at fixed energy
(full 12-dim state, tangent-map Jacobian, 5 iterations), accepted only if the closure drops 3x and T* moves < 1e-6 relative;
the indices before the polish are kept as a0, b0; a 150 s alarm skips pathological orbits; (3) indices from traces and,
independently, from the eigenvalues.  Output: one JSON line per orbit."""
import numpy as np, sys, os, csv, json
from multiprocessing import Pool
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3
D = os.path.join(here, '../../20261210-three-body/work/data/')
Om = np.block([[np.zeros((6, 6)), np.eye(6)], [-np.eye(6), np.zeros((6, 6))]])

def ic(vx, vy, m3): return np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx/m3, -2*vy/m3], float)

def mono(x, m, T, h=0.01, hmin=0.00125):
    """monodromy at step h0 = h, halving h0 until the relative symplectic defect of M is < 1e-9 (accuracy proxy)."""
    Sg = np.diag(np.concatenate([np.ones(6), np.repeat(m, 2)])); Si = np.linalg.inv(Sg)
    while True:
        xe, M, V, quad, info = L3.flowvar(x, m, T, h)
        Mp = Sg@M@Si; sd = np.abs(Mp.T@Om@Mp-Om).max()/max(1.0, np.abs(M).max())
        if sd < 1e-9 or h <= hmin*1.01: return xe, M, V, info, h, sd
        h *= 0.5

def margin(a, b):
    """d = max(|a|,|b|) - 2 for real indices (d < 0: elliptic-elliptic); +inf for a complex quadruplet."""
    if abs(a.imag) > 1e-6*max(1, abs(a)): return float('inf')
    return max(abs(a.real), abs(b.real)) - 2

class _TO(BaseException): pass

def work(job):
    key, m3, vx, vy, T, meta = job
    import time, signal; t0 = time.time()
    def _alarm(*a): raise _TO('timeout 150 s')
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(400 if os.environ.get('REDO') == '1' else 150)
    m = np.array([1.0, 1.0, m3]); x = ic(vx, vy, m3)
    try:
        FAST = os.environ.get('FAST') == '1'      # FAST: h0 in {0.01, 0.005} only, no polish (classification at 1e-3 only)
        REDO = os.environ.get('REDO') == '1'      # REDO: second pass for near-collision orbits, h0 from 0.00125 down to 0.00015625, no polish
        if REDO: xe, M, V, info, h, sd = mono(x, m, T, h=0.00125, hmin=0.00015625)
        else: xe, M, V, info, h, sd = mono(x, m, T, hmin=0.005 if FAST else 0.00125)
        clo0 = float(np.linalg.norm(xe-x)); E = L3.energy(x, m); Ts0 = T*abs(E)**1.5
        a0, b0 = L3.indices(M); d0 = margin(a0, b0)
        polished = False; clo = clo0; Ts = Ts0
        # polish only when it can matter: marginal orbits (|d| < 1e-2) that do not close to 1e-10
        if abs(d0) < 1e-2 and clo0 > 1e-10 and not FAST and not REDO:
            try:
                x2, T2, c2, aux = L3.newton(x, T, 0.0, m, h=h, E0=E, tol=1e-12, itmax=5)
                Ts2 = T2*abs(L3.energy(x2, m))**1.5
                if c2 < 0.3*clo0 and abs(Ts2-Ts0) < 1e-6*Ts0:
                    x, T = x2, T2; xe, M, V, info, h, sd = mono(x, m, T, h=h); clo = float(np.linalg.norm(xe-x)); polished = True; Ts = Ts2
            except Exception as e:
                pass
        a, b = L3.indices(M); ea, eb, ev = L3.indices_eig(M)
        typ = L3.classify(a, b, tol=1e-6)
        out = dict(key=key, m3=m3, T=T, Ts=Ts, clo0=clo0, clo=clo, polished=polished, h=h, sympl=float(sd), a0=[a0.real, a0.imag], b0=[b0.real, b0.imag],
                   a=[a.real, a.imag], b=[b.real, b.imag], ea=[ea.real, ea.imag], eb=[eb.real, eb.imag],
                   lam_max=float(np.abs(ev).max()), type=typ, rmin=float(info[0]), L=L3.angmom(x, m), c=float(L3.vindex(V)), sec=time.time()-t0, fast=FAST, **meta)
    except (Exception, _TO) as e:
        out = dict(key=key, error=str(e), m3=m3, T=T, **meta)
    signal.alarm(0)
    return out

def jobs(which):
    J = []
    if which in ('sat', 'chor'):
        f = 'sofia_sat821.csv' if which == 'sat' else 'sofia_chor462.csv'
        for r in csv.DictReader(open(D+f)):
            J.append((f"{which}{r['N']}", 1.0, float(r['vx']), float(r['vy']), float(r['T']),
                      dict(cat=which, N=int(r['N']), k=int(r['k']), stable_cat=int(r['stable']), choreo=int(r['choreo']), Ts_cat=float(r['Tstar']))))
    if which == 'liao':
        for r in csv.DictReader(open(D+'liao2017_equal_mass.csv')):
            J.append((f"{r['cls']}_{r['n']}", 1.0, float(r['v1']), float(r['v2']), float(r['T']), dict(cat='liao', cls=r['cls'], word=r['word'], Lf=int(r['Lf']))))
    if which == 'uneq':
        for r in csv.DictReader(open(D+'liao2018_unequal_mass.csv')):
            J.append((f"{r['cls']}_{r['n']}|m3={r['m3']}", float(r['m3']), float(r['v1']), float(r['v2']), float(r['T']), dict(cat='uneq', cls=r['cls'], word=r['word'], Lf=int(r['Lf']))))
    return J

if __name__ == '__main__':
    which = sys.argv[1]; J = jobs(which)
    if len(sys.argv) > 2: J = J[::int(sys.argv[2])]          # optional subsampling stride
    fn = os.path.join(here, f'craftsman_T013_census_{which}.jsonl')
    if os.environ.get('REDO') == '1':          # redo the orbits whose first-pass symplectic defect is >= 1e-7
        # priority list: first-pass stable/marginal candidates first, then the orbits whose first-pass monodromy is garbage
        order = json.load(open(os.path.join(here, f'craftsman_T013_census_{which}_redo_keys.json')))
        byk = {j[0]: j for j in J}; J = [byk[k] for k in order if k in byk]; fn = os.path.join(here, f'craftsman_T013_census_{which}_redo.jsonl')
    done = set(json.loads(l)['key'] for l in open(fn)) if os.path.exists(fn) else set()      # resume
    J = [j for j in J if j[0] not in done]
    import random
    if os.environ.get('REDO') != '1': random.Random(13).shuffle(J)      # random order, so that an interrupted run is a random sample
    with Pool(int(os.environ.get('NP', '3'))) as p, open(fn, 'a') as f:
        for k, o in enumerate(p.imap_unordered(work, J, chunksize=1)):
            f.write(json.dumps(o)+'\n'); f.flush()
    print("done", which, len(J))
