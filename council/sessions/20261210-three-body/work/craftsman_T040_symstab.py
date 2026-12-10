# CRAFTSMAN T040 (Architect T031 sec.3): for each catalogue orbit, numerically determine its symmetry group
# Sym(x) inside G^ = S3 x <m> x <time reversal> (mass-preserving relabellings only) and compare with the class
# stabiliser Stab(c) computed combinatorially (Intuitionist's stab, = Corollary S, checked 2795/2795 by Architect)
# from the orbit's own reduced syzygy sequence.
#
# Sym test: integrate one full period (DOP853 1e-12, dense output).  Configuration mod rotation+translation is
# f = (r01^2, r02^2, r12^2, 2*signed area).  g = (p, det) acts by permuting distances and area -> sgn(p)*det*area.
# forward  : exists c with f(t+c) = f_g(t)   (shift found by FFT cross-correlation on N grid points, refined
#            continuously with the dense output);
# reversor : exists c with f(c-t) = f_g(t).
# Residual = max_t |f(t+c)-f_g(t)| / max|f|.  Element counted symmetric if residual < THR (gap reported).
import csv, sys, itertools, json
from multiprocessing import Pool
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
W = __file__.rsplit('/', 1)[0]
sys.path.insert(0, W)
from craftsman_T018_syzygy_times import make_rhs
from intuitionist_T0xx_B3_classes import stab, digits
PERMS = list(itertools.permutations(range(3)))
PAIRS = [(0, 1), (0, 2), (1, 2)]
GRIDSKIP = 0.05
def sgn(p): return 1 if sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3)) % 2 == 0 else -1
def feats(Y):
    q = Y[:6].reshape(3, 2, -1)
    d = [((q[j]-q[i])**2).sum(0) for i, j in PAIRS]
    u, w = q[1]-q[0], q[2]-q[0]
    return np.array(d + [u[0]*w[1]-u[1]*w[0]])          # shape (4, N)
def act(F, p, det):
    # new body i := old body p[i]; distance (i,j) new = old (p[i],p[j])
    idx = {frozenset(pr): k for k, pr in enumerate(PAIRS)}
    G = np.empty_like(F)
    for k, (i, j) in enumerate(PAIRS): G[k] = F[idx[frozenset((p[i], p[j]))]]
    G[3] = sgn(p)*det*F[3]
    return G
def reduce_cyclic(s):
    s = list(s); ch = True
    while ch and len(s) > 1:
        ch = False
        for i in range(len(s)):
            if s[i] == s[(i+1) % len(s)]:
                j = (i+1) % len(s)
                s = [x for k, x in enumerate(s) if k not in (i, j)]; ch = True; break
    return s
def ename(p, det, rev):
    nfix = sum(p[i] == i for i in range(3))
    return ('id' if nfix == 3 else '(ij)' if nfix == 1 else 'sig') + ('m' if det == -1 else '') + ('R' if rev else '')
def run(args):
    key, m, y0, T = args
    rhs = make_rhs(m)
    def area(t, y):
        q = y[:6].reshape(3, 2); u = q[1]-q[0]; w = q[2]-q[0]; return u[0]*w[1]-u[1]*w[0]
    sol = solve_ivp(rhs, (0, T), y0, method='DOP853', rtol=1e-12, atol=1e-12, dense_output=True, events=area)
    closure = float(np.linalg.norm(sol.y[:, -1]-y0))
    if not np.isfinite(closure) or closure > 1e-3:
        return dict(key=key, closure=closure, bad=True)
    # syzygy sequence: middle body at each collinear event
    s = []
    # t=0 is an Euler (collinear) configuration with body index 2 in the middle; solve_ivp does not report events at t0,
    # and the one at t=T may or may not be reported: keep events in (0, T - 1e-7*T) and add t=0 by hand.
    ev = [(te, ye) for te, ye in zip(sol.t_events[0], sol.y_events[0]) if 1e-4*T < te < T*(1-1e-4)]
    for ye in [y0] + [ye for te, ye in ev]:
        q = ye[:6].reshape(3, 2); c = q.mean(0); d = q-c; e = d[np.argmax((d**2).sum(1))]
        s.append(int(np.argsort(d @ e)[1]))
    raw_n = len(s)
    r = reduce_cyclic(s)
    st = stab(tuple(r)) if len(r) >= 2 and len(r) % 2 == 0 else []
    stabset = sorted(ename(p, -1 if mi else 1, rv) for (p, mi, rv) in st)
    stabkeys = set((tuple(p), -1 if mi else 1, rv) for (p, mi, rv) in st)
    N = 8192 if T < 60 else 16384
    t = np.linspace(0, T, N, endpoint=False)
    F = feats(sol.sol(t)); scale = np.abs(F).max()
    fT = lambda tt: feats(sol.sol(np.mod(tt, T)))
    res = []
    allowed = [p for p in PERMS if all(abs(m[p[i]]-m[i]) < 1e-12 for i in range(3))]
    FF = np.fft.fft(F, axis=1)
    for p in allowed:
        for det in (1, -1):
            G = act(F, p, det)
            for rev in (0, 1):
                if p == (0, 1, 2) and det == 1 and rev == 0: continue
                H = G[:, (-np.arange(N)) % N] if rev else G   # H(s): f(c+s) should equal H(s)
                # sum_s |F(s+k)-H(s)|^2 = const - 2 corr(k)
                corr = np.real(np.fft.ifft(FF*np.conj(np.fft.fft(H, axis=1)), axis=1)).sum(0)
                R2 = (F**2).sum() + (H**2).sum() - 2*corr
                k0 = int(np.argmin(R2))
                gridres = np.abs(np.roll(F, -k0, axis=1) - H).max() / scale     # max residual at the best grid shift
                if gridres > GRIDSKIP:      # clearly not a symmetry: report the grid residual, skip refinement
                    res.append((ename(p, det, rev), tuple(p), det, rev, float(gridres), float(t[k0]/T), 'grid')); continue
                best = (np.inf, 0.0)
                for k in [k0]:
                    c0 = t[k]
                    if rev:
                        obj = lambda c: np.abs(fT(c - t[::64]) - G[:, ::64]).max()
                    else:
                        obj = lambda c: np.abs(fT(t[::64] + c) - G[:, ::64]).max()
                    o = minimize_scalar(obj, bounds=(c0 - 2*T/N, c0 + 2*T/N), method='bounded',
                                        options={'xatol': 1e-12*T})
                    if o.fun < best[0]: best = (o.fun, o.x)
                c = best[1]
                full = (np.abs(fT(c - t) - G).max() if rev else np.abs(fT(t + c) - G).max()) / scale
                res.append((ename(p, det, rev), tuple(p), det, rev, float(full), float(np.mod(c, T)/T), 'refined'))
    return dict(key=key, closure=closure, raw_n=raw_n, red=r, n_s=len(r), digits=(digits(r)[0] if len(r) >= 2 and digits(r) else None),
                stab=stabset, stabkeys=sorted([list(k[0]), k[1], k[2]] for k in stabkeys), res=res)
def jobs_from(name):
    J = []
    if name == 'liao':
        for r in csv.DictReader(open(W + '/data/liao2017_equal_mass.csv')):
            v1, v2 = float(r['v1']), float(r['v2'])
            J.append((f"{r['cls']}_{r['n']}", (1.0, 1.0, 1.0), np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1, -2*v2]), float(r['T'])))
    elif name == 'unequal':
        for r in csv.DictReader(open(W + '/data/liao2018_unequal_mass.csv')):
            v1, v2, m3 = float(r['v1']), float(r['v2']), float(r['m3'])
            J.append((f"{r['cls']}_{r['n']}_m{r['m3']}", (1.0, 1.0, m3), np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1/m3, -2*v2/m3]), float(r['T'])))
    elif name == 'unequalsub':        # all class II.A/II.B/II.D/I.C rows + 120 random others
        R = list(csv.DictReader(open(W + '/data/liao2018_unequal_mass.csv')))
        rng = np.random.default_rng(41); oth = [r for r in R if r['cls'] in ('I.A', 'I.B', 'II.C')]
        pick = [r for r in R if r['cls'] in ('II.A', 'II.B', 'II.D', 'I.C')] + [oth[i] for i in sorted(rng.choice(len(oth), 120, replace=False))]
        for r in pick:
            v1, v2, m3 = float(r['v1']), float(r['v2']), float(r['m3'])
            J.append((f"{r['cls']}_{r['n']}_m{r['m3']}", (1.0, 1.0, m3), np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1/m3, -2*v2/m3]), float(r['T'])))
    elif name in ('chor', 'sat'):
        fn = {'chor': 'sofia_chor462.csv', 'sat': 'sofia_sat821.csv'}[name]
        for r in csv.DictReader(open(W + '/data/' + fn)):
            v1, v2 = float(r['vx']), float(r['vy'])
            J.append((f"{name}_{r['N']}_k{r['k']}_c{r['choreo']}", (1.0, 1.0, 1.0), np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1, -2*v2]), float(r['T'])))
    elif name in ('euler3', 'eulersample'):
        rows = [l.split() for l in open('/tmp/sofia/e_100_12431.txt')]
        syz = [l.split()[0] for l in open('/tmp/sofia/e_syz_12431.txt')]
        seen = set(); cand = []
        for (vx, vy, T, Ts), st in zip(rows, syz):
            key = round(float(Ts), 6)
            if key in seen: continue
            seen.add(key)
            q = [int(c) for c in st]; q = q[:-1] if q[0] == q[-1] else q; n = len(q)
            is3 = n % 3 == 0 and any(all(q[(i+n//3) % n] == sg[q[i]] for i in range(n)) for sg in ({1: 2, 2: 3, 3: 1}, {1: 3, 3: 2, 2: 1}))
            cand.append((is3, float(Ts), float(vx), float(vy), float(T)))
        if name == 'euler3': cand = [c for c in cand if c[0]]
        else:
            rng = np.random.default_rng(40); idx = rng.choice(len(cand), 400, replace=False); cand = [cand[i] for i in sorted(idx)]
        for is3, Ts, v1, v2, T in cand:
            J.append((f"E_{Ts:.6f}_s3{int(is3)}", (1.0, 1.0, 1.0), np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1, -2*v2]), T))
    return J
if __name__ == '__main__':
    name = sys.argv[1]; J = jobs_from(name)
    if len(sys.argv) > 2: J = [j for j in J if float(j[3]) <= float(sys.argv[2])]
    fn = W + f'/data/craftsman_T040_symstab_{name}.jsonl'
    import os
    done = set(json.loads(l)['key'] for l in open(fn)) if os.path.exists(fn) else set()
    J = [j for j in J if j[0] not in done]
    if name == 'liao':     # class II first (II.A, II.B, then II.C by period), then the rest
        J.sort(key=lambda j: (0 if j[0].startswith('II.A') or j[0].startswith('II.B') else 1 if j[0].startswith('II.C') else 2, j[3]))
    out = open(fn, 'a')
    with Pool(int(__import__("os").environ.get("NP", "4"))) as P:
        for d in P.imap_unordered(run, J, chunksize=1):
            out.write(json.dumps(d) + '\n'); out.flush()
