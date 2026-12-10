# CRAFTSMAN T018 breakout B2(iii): test Theorem C (choreography => w=g^3, tr g odd, n_s = 0 mod 3)
# by INDEPENDENT integration (double precision DOP853, rtol=atol=1e-13) of catalogue initial conditions:
#   - Hristov et al. 821 figure-eight satellites (arXiv:2203.02793), their own choreography flag and power k
#   - Hristov et al. 462 trivial choreographies (arXiv:2210.00594)
#   - Li-Liao 2017 695 equal-mass orbits (is any of them a choreography?)
# For each orbit: integrate to T/2, reflect with the reversor (q_i(T-t) = -q_{(12)i}(t)) to get the full syzygy
# sequence; measure the choreography residual  min_sigma |q_{sigma(i)}(T/3) - q_i(0)| + |v...| over 3-cycles sigma;
# reduce the syzygy sequence, compute n_s, the L/R cutting word eps_i = (-1)^i (s_{i+1}-s_i mod 3 -> +-1),
# M = prod over the period, and when n_s % 3 == 0, g = prod over the first n_s/3 letters (after testing that the
# syzygy sequence is invariant under shift by n_s/3 composed with a 3-cycle), tr g and tr M.
# usage: python3 craftsman_T018_choreo.py {sat|chor|liao} [maxT]
import csv, json, sys, numpy as np
from scipy.integrate import solve_ivp
from multiprocessing import Pool
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from craftsman_T018_syzygy_times import make_rhs, area, middle
W = __file__.rsplit('/', 1)[0]
L = np.array([[1, 0], [1, 1]], dtype=object); R = np.array([[1, 1], [0, 1]], dtype=object)
def reduce_cyclic(seq):
    s = list(seq); changed = True
    while changed and len(s) > 1:
        changed = False
        for i in range(len(s)):
            if s[i] == s[(i+1) % len(s)]:
                j = (i+1) % len(s)
                s = [x for k, x in enumerate(s) if k not in (i, j)]; changed = True; break
    return s
def eps_word(s):
    n = len(s); out = []
    for i in range(n):
        d = (s[(i+1) % n] - s[i]) % 3; d = 1 if d == 1 else -1
        out.append(d * (1 if i % 2 == 0 else -1))
    return out
def mprod(eps):
    M = np.array([[1, 0], [0, 1]], dtype=object)
    for e in eps: M = M.dot(L if e > 0 else R)
    return M
def run(args):
    key, vx, vy, T = args
    y0 = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float)
    sol = solve_ivp(make_rhs((1, 1, 1)), (0, T/2), y0, method='DOP853', rtol=1e-13, atol=1e-13, events=area, dense_output=True)
    yh = sol.y[:, -1]; q = yh[:6].reshape(3, 2); v = yh[6:].reshape(3, 2)
    fix_err = float(np.linalg.norm(q[2]) + np.linalg.norm(q[0]+q[1]) + np.linalg.norm(v[0]-v[1]))
    y3 = sol.sol(T/3); res = []
    for sig in ((1, 2, 0), (2, 0, 1)):     # q_{sig(i)}(T/3) == q_i(0)
        P = y3[:6].reshape(3, 2)[list(sig)]; V = y3[6:].reshape(3, 2)[list(sig)]
        res.append(float(np.linalg.norm(P - y0[:6].reshape(3, 2)) + np.linalg.norm(V - y0[6:].reshape(3, 2))))
    eps = 1e-8*T
    ev = [middle(y) for t, y in zip(sol.t_events[0], sol.y_events[0]) if eps < t < T/2-eps]
    sw = {1: 2, 2: 1, 3: 3}
    raw = [3] + ev + [3] + [sw[s] for s in ev[::-1]]
    s = reduce_cyclic(raw); n = len(s)
    e = eps_word(s); M = mprod(e); trM = abs(int(M[0, 0] + M[1, 1]))
    out = dict(key=key, T=T, fix_err=fix_err, choreo_res=min(res), n_raw=len(raw), n_s=n, trM=str(trM))
    if n % 3 == 0 and n > 0:
        m = n // 3
        shift_ok = any(all((s[(i+m) % n] - s[i]) % 3 == c for i in range(n)) for c in (1, 2))
        g = mprod(e[:m]); t = abs(int(g[0, 0] + g[1, 1]))
        out.update(shift3=shift_ok, eps_periodic=(e[m:]+e[:m] == e), trg=str(t), trg_odd=(t % 2 == 1),
                   cube_ok=(trM == t**3 - 3*t))
    return out
if __name__ == '__main__':
    which = sys.argv[1]; maxT = float(sys.argv[2]) if len(sys.argv) > 2 else 1e9
    if which in ('sat', 'chor'):
        rows = list(csv.DictReader(open(W + f'/data/sofia_{"sat821" if which=="sat" else "chor462"}.csv')))
        jobs = [(f"{which}{r['N']}|k={r['k']}|ch={r['choreo']}", float(r['vx']), float(r['vy']), float(r['T'])) for r in rows if float(r['T']) <= maxT]
    else:
        rows = list(csv.DictReader(open(W + '/data/liao2017_equal_mass.csv')))
        jobs = [(r['cls']+'_'+r['n'], float(r['v1']), float(r['v2']), float(r['T'])) for r in rows if float(r['T']) <= maxT]
    with Pool(4) as p: out = p.map(run, jobs, chunksize=1)
    json.dump(out, open(W + f'/data/craftsman_T018_choreo_{which}.json', 'w'))
    print(which, 'orbits integrated:', len(out))
