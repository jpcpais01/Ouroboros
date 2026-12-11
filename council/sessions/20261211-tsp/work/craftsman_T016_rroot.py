"""CRAFTSMAN T016: exact test of the VISIONARY's rooted conjecture R(rho) (T015).

R(rho):  x a subtour point, u a vertex, d supported on delta(u), 0 <= d <= x, d(delta(u)) = mu = 2 - 2/rho.
         Then rho (x - d) dominates a convex combination of tours (connected Eulerian spanning multigraphs).
For z = x - d put   t*(z) = min{ t : t z in Q } = max_{c >= 0, c.z = 1} min_F c(F).
The cut delta(u) gives t*(z) >= 2/(2-mu) always.  R(rho) at (x,u,d)  <=>  t*(z) = 2/(2-mu).
By convexity in d it is enough to test the extreme d (edges at u removed completely, one partially).

Method: column generation.  Master LP (float, HiGHS dual simplex) over a pool of tours; pricing = exact graphical TSP on
supp(z) (shortest-path closure + Held-Karp with reconstruction).  Tours live in supp(z), multiplicities 0,1,2.
Certificates (exact, Fractions):
  UPPER: the final law is rounded to rationals lam (sum 1); we verify  sum_F lam_F F_e <= rho0 z_e for every edge, exactly,
         with rho0 = 2/(2-mu).  Together with the cut bound this PROVES t*(z) = rho0, i.e. R holds at (x,u,d).
  LOWER (only if the float value exceeds rho0): integer costs c, exact integer Held-Karp optimum OPT(c);
         OPT(c)/(c.z) > rho0 exactly  would REFUTE R at that mass.
Usage:  python3 -I craftsman_T016_rroot.py <mode> ...      (see __main__)
"""
import sys, os, time, itertools, random
from fractions import Fraction as Fr
from math import gcd
import numpy as np
from scipy.optimize import linprog

INF_F = 1e18


def closure(n, edges, cost):
    """all-pairs shortest paths in the support graph; returns dist, nxt (for path reconstruction)"""
    big = INF_F if isinstance(cost[0], float) else (1 << 60)
    dist = [[big] * n for _ in range(n)]
    nxt = [[-1] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0; nxt[i][i] = i
    for (u, v), c in zip(edges, cost):
        if c < dist[u][v]:
            dist[u][v] = dist[v][u] = c; nxt[u][v] = v; nxt[v][u] = u
    for a in range(n):
        da = dist[a]
        for i in range(n):
            dia = dist[i][a]
            if dia >= big:
                continue
            di = dist[i]
            for j in range(n):
                s = dia + da[j]
                if s < di[j]:
                    di[j] = s; nxt[i][j] = nxt[i][a]
    return dist, nxt


_free_cache = {}


def held_karp_tour(n, dist):
    """exact min Hamiltonian cycle for the (closure) matrix dist; returns (value, cyclic order of vertices)"""
    N = n - 1
    isint = not isinstance(dist[0][1], float)
    c = np.array(dist, dtype=object if isint else float)
    if isint:
        c = np.array(dist, dtype=np.int64); big = np.int64(1 << 60)
    else:
        big = INF_F
    dp = np.full((1 << N, N), big, dtype=c.dtype)
    bp = np.full((1 << N, N), -1, dtype=np.int8)
    for j in range(N):
        dp[1 << j, j] = c[n - 1, j]
    cc = c[:N, :N]
    if N not in _free_cache:
        _free_cache[N] = [np.array([k for k in range(N) if not (m >> k) & 1], dtype=np.int64) for m in range(1 << N)]
    free = _free_cache[N]
    bits = (1 << np.arange(N)).astype(np.int64)
    for mask in range(1, (1 << N) - 1):
        row = dp[mask]
        act = row < big
        if not act.any():
            continue
        cand = np.where(act[:, None], row[:, None] + cc, big)
        ks = free[mask]
        arg = cand[:, ks].argmin(axis=0)
        best = cand[arg, ks]
        nm = mask | bits[ks]
        imp = best < dp[nm, ks]
        dp[nm[imp], ks[imp]] = best[imp]
        bp[nm[imp], ks[imp]] = arg[imp]
    full = (1 << N) - 1
    fin = dp[full] + c[:N, n - 1]
    j = int(fin.argmin()); val = fin[j]
    order = [n - 1]; mask = full
    while j >= 0 and mask:
        order.append(j)
        pj = int(bp[mask, j]); mask ^= 1 << j; j = pj
    assert len(order) == n
    return (int(val) if isint else float(val)), order


def min_tour(n, edges, cost, eidx):
    """min cost connected Eulerian spanning multigraph of the support graph: (value, multiplicity vector)"""
    dist, nxt = closure(n, edges, cost)
    val, order = held_karp_tour(n, dist)
    mult = [0] * len(edges)
    for a, b in zip(order, order[1:] + order[:1]):
        while a != b:
            w = nxt[a][b]
            mult[eidx[(min(a, w), max(a, w))]] += 1
            a = w
    mult = [m if m <= 2 else (2 - m % 2) for m in mult]       # drop pairs of copies: stays connected and Eulerian
    return val, tuple(mult)


def is_tour(n, edges, mult):
    deg = [0] * n; adj = {i: [] for i in range(n)}
    for (u, v), m in zip(edges, mult):
        if m:
            deg[u] += m; deg[v] += m; adj[u].append(v); adj[v].append(u)
    if any(d % 2 or d == 0 for d in deg):
        return False
    seen = {0}; st = [0]
    while st:
        a = st.pop()
        for b in adj[a]:
            if b not in seen:
                seen.add(b); st.append(b)
    return len(seen) == n


def extreme_d(xu, mass):
    """vertices of {0 <= d <= xu, sum d = mass}, exact"""
    k = len(xu); res = set()
    for frac in range(k):
        others = [i for i in range(k) if i != frac]
        for full in itertools.product((0, 1), repeat=k - 1):
            d = [Fr(0)] * k
            for i, f in zip(others, full):
                d[i] = xu[i] * f
            rest = mass - sum(d)
            if 0 <= rest <= xu[frac]:
                d[frac] = rest
                res.add(tuple(d))
    return sorted(res)


def tstar(n, edges, z, pool, rho0, rng, maxit=400, tol=1e-9):
    """edges/z: full support of x with z = x-d (z_e may be 0: such edges are forbidden).
    pool: set of tours (multiplicity tuples over `edges`), shared between calls and extended in place.
    Returns dict(status, value(float), cert) ; status in {'UPPER-CERT','LOWER-CERT','FLOAT-ONLY'}"""
    m = len(edges)
    live = [k for k in range(m) if z[k] > 0]
    ledges = [edges[k] for k in live]
    eidx = {e: i for i, e in enumerate(ledges)}
    zf = np.array([float(z[k]) for k in live])

    def lift(mult):
        full = [0] * m
        for i, k in enumerate(live):
            full[k] = mult[i]
        return tuple(full)
    dead = [k for k in range(m) if z[k] == 0]
    cols = [F for F in pool if all(F[k] == 0 for k in dead)]
    seen = set(cols)

    def add(cost):
        val, mult = min_tour(n, ledges, cost, eidx)
        F = lift(mult)
        if F not in seen:
            seen.add(F); cols.append(F); pool.add(F)
            return val, True
        return val, False
    if len(cols) < 3:
        add([1.0] * len(live))
        for _ in range(6):
            add([rng.random() + 0.05 for _ in live])
    it = 0; lb = 0.0
    while True:
        it += 1
        Fm = np.array(cols, dtype=float)[:, live].T                         # live edges x tours
        k = Fm.shape[1]
        A = np.hstack([Fm, -zf[:, None]])
        c = np.zeros(k + 1); c[-1] = 1
        Aeq = np.ones((1, k + 1)); Aeq[0, -1] = 0
        res = linprog(c, A_ub=A, b_ub=np.zeros(len(live)), A_eq=Aeq, b_eq=[1.0],
                      bounds=[(0, None)] * (k + 1), method='highs-ds')
        assert res.status == 0, res.message
        t = res.fun; lam = res.x[:k]
        y = np.clip(-res.ineqlin.marginals, 0, None)                         # costs, y.z = 1
        if t <= rho0 + tol:
            break
        val, new = add([float(v) for v in y])
        lb = max(lb, val / float(y @ zf))
        if (not new) or val >= t - tol or it >= maxit:
            break
    # ---------- certificates
    if t <= rho0 + 1e-7:
        for D in (60, 1000, 10**5, 10**7, 10**9):
            lamF = [Fr(float(v)).limit_denominator(D) if v > 1e-10 else Fr(0) for v in lam]
            s = sum(lamF)
            if s == 0:
                continue
            ok = True
            for kk in live:
                if sum(l * cols[j][kk] for j, l in enumerate(lamF) if l) > rho0 * z[kk] * s:
                    ok = False; break
            if ok:
                return dict(status='UPPER-CERT', value=float(t), it=it, ntours=sum(1 for l in lamF if l),
                            cert=[(l / s, cols[j]) for j, l in enumerate(lamF) if l])
        return dict(status='FLOAT-ONLY', value=float(t), it=it, note='rounding failed')
    # float value above rho0: try an exact lower certificate
    best = None
    for L in (10**3, 10**5, 10**7):
        ci = [int(round(float(v) * L)) for v in y]
        val, _ = min_tour(n, ledges, ci, eidx)
        den = sum(Fr(ci[i]) * z[k] for i, k in enumerate(live))
        if den > 0:
            lbx = Fr(val) / den
            if best is None or lbx > best[0]:
                best = (lbx, ci, val)
    if best and best[0] > rho0:
        return dict(status='LOWER-CERT', value=float(t), it=it, lb=best[0], cost=best[1], opt=best[2], live=live)
    return dict(status='FLOAT-ONLY', value=float(t), it=it, note='above rho0 in floats, no exact certificate', lb=best[0] if best else None)


def check_subtour(n, edges, x):
    deg = [Fr(0)] * n
    for (u, v), xe in zip(edges, x):
        deg[u] += xe; deg[v] += xe
    if any(d != 2 for d in deg):
        return False
    S = np.arange(1, 1 << (n - 1), dtype=np.int64)
    L = 1
    for xe in x:
        L = L * xe.denominator // gcd(L, xe.denominator)
    tot = np.zeros(len(S), dtype=np.int64)
    for (u, v), xe in zip(edges, x):
        tot += (((S >> u) ^ (S >> v)) & 1) * int(xe * L)
    return int(tot.min()) >= 2 * L


def run_point(name, n, edges, x, masses, rng, extreme_only=True, verbose=False, roots=None):
    """tests R at every root and every extreme d, for each mass; prints one line per mass"""
    assert check_subtour(n, edges, x), "not a subtour point"
    pool = set(); out = {}
    for mu in masses:
        rho0 = Fr(2) / (2 - mu); t0 = time.time()
        cnt = dict(total=0, upper=0, lower=0, flo=0); worst = (0.0, None); nmax = 0
        for u in (range(n) if roots is None else roots):
            idx = [k for k, e in enumerate(edges) if u in e]
            for d in extreme_d([x[k] for k in idx], mu):
                z = list(x)
                for k, dk in zip(idx, d):
                    z[k] = x[k] - dk
                r = tstar(n, edges, z, pool, rho0, rng)
                cnt['total'] += 1
                if r['status'] == 'UPPER-CERT':
                    cnt['upper'] += 1; nmax = max(nmax, r['ntours'])
                    # independent re-verification of the certificate
                    for lamv, F in r['cert']:
                        assert is_tour(n, edges, F)
                    assert sum(l for l, F in r['cert']) == 1
                elif r['status'] == 'LOWER-CERT':
                    cnt['lower'] += 1
                    print(f"   !!! COUNTEREXAMPLE {name} mu={mu} u={u} d={[str(t) for t in d]}: t* >= {r['lb']} = {float(r['lb']):.6f} > {rho0}"
                          f"  cost={r['cost']} on edges {[edges[k] for k in r['live']]} OPT={r['opt']}", flush=True)
                else:
                    cnt['flo'] += 1
                    print(f"   ??? FLOAT-ONLY {name} mu={mu} u={u} d={[str(t) for t in d]}: {r}", flush=True)
                if r['value'] > worst[0]:
                    worst = (r['value'], (u, [str(t) for t in d]))
                if verbose:
                    print(f"      u={u} d={[str(t) for t in d]}: {r['status']} {r['value']:.6f} it={r['it']}", flush=True)
        out[mu] = cnt
        print(f"{name} | mu={mu} rho0={rho0}: {cnt['total']} (u,d) pairs: {cnt['upper']} certified = rho0, "
              f"{cnt['lower']} refuted, {cnt['flo']} float-only; max float value {worst[0]:.6f}; "
              f"max #tours in a certificate {nmax}; pool {len(pool)} [{time.time()-t0:.0f}s]", flush=True)
    return out


def read_chp(path, n):
    """Boyd format: one vertex per line, values a/b in edge order 12,13,..,1n,23,..  (strict parser, data only)"""
    import re
    tok = re.compile(r'^\d{1,3}/\d{1,3}$')
    E = list(itertools.combinations(range(n), 2))
    out = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith('c'):
                continue
            parts = line.split()
            if len(parts) != len(E) or not all(tok.match(p) for p in parts):
                raise ValueError("unexpected line")
            vals = [Fr(int(p.split('/')[0]), int(p.split('/')[1])) for p in parts]
            out.append(([e for e, v in zip(E, vals) if v > 0], [v for v in vals if v > 0]))
    return out


def cv_point(N, p):
    edges = [(i, i + 1) for i in range(N - 1)] + [(0, N - 1)]; x = [Fr(1, 2)] * N
    for i in range(N):
        if p[i] > i:
            edges.append((i, p[i])); x.append(Fr(1))
    return edges, x


def envelope_point(a, b, c):
    edges = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]; x = [Fr(1, 2)] * 6; nxt = 6
    for i, k in enumerate((a, b, c)):
        chain = [i] + list(range(nxt, nxt + k)) + [3 + i]; nxt += k
        for u, v in zip(chain, chain[1:]):
            edges.append((min(u, v), max(u, v))); x.append(Fr(1))
    return nxt, edges, x


if __name__ == '__main__':
    mode = sys.argv[1]
    rng = random.Random(20261211)
    M = [Fr(1, 2), Fr(2, 3)]                       # R(4/3) and R(3/2)
    if mode == 'named':
        e = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
        run_point("prism", 6, e, [Fr(1, 2)] * 6 + [Fr(1)] * 3, M, rng)
        e = list(itertools.combinations(range(5), 2)); run_point("K5/2", 5, e, [Fr(1, 2)] * 10, M, rng)
        for abc in ((1, 1, 1), (2, 2, 2), (0, 1, 3), (1, 2, 3)):
            n, e, x = envelope_point(*abc); run_point(f"E{abc} n={n}", n, e, x, M, rng)
    elif mode == 'strict12':
        for p in ((2, 7, 0, 9, 10, 11, 8, 1, 6, 3, 4, 5), (2, 7, 0, 11, 8, 9, 10, 1, 4, 5, 6, 3)):
            e, x = cv_point(12, p); run_point(f"strict N=12 {p}", 12, e, x, M, rng)
    elif mode in ('chp', 'chpall'):
        # chp <file> <n> <first> <count> [seed for a random sample; 0 = in file order] [time limit s]
        path, n, first, count = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
        seed = int(sys.argv[6]) if len(sys.argv) > 6 else 0
        tlim = float(sys.argv[7]) if len(sys.argv) > 7 else 1e9
        V = read_chp(path, n)
        nonhalf = [(i, v) for i, v in enumerate(V) if max(f.denominator for f in v[1]) >= (3 if mode == 'chp' else 1)]
        print(f"# {path}: {len(V)} vertices, {len(nonhalf)} selected (mode {mode}: chp = some denominator >= 3, chpall = all)", flush=True)
        if seed:
            random.Random(seed).shuffle(nonhalf)
        t0 = time.time(); done = 0; tot = {mu: dict(total=0, upper=0, lower=0, flo=0) for mu in M}
        for i, (edges, x) in nonhalf[first:first + count]:
            if time.time() - t0 > tlim:
                break
            dens = sorted(set(f.denominator for f in x))
            o = run_point(f"CHP n={n} #{i} m={len(edges)} denoms={dens}", n, edges, x, M, rng)
            done += 1
            for mu in M:
                for k in tot[mu]:
                    tot[mu][k] += o[mu][k]
        print(f"# SUMMARY n={n}: {done} vertices tested; " + "; ".join(f"mu={mu}: {tot[mu]}" for mu in M) + f" [{time.time()-t0:.0f}s]", flush=True)
