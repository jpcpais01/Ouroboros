"""SKEPTIC T020: independent audit of T016 (Lemma J), T017 (Theorem E, Subdivision Lemma), T019 (Q-kill, SK-2 kill, R).
All code here is my own (brute force over {0,1,2}^E, no column generation, no code of the audited members except
instance generators where stated).  Parts:
  A  Theorem E: (a) law = valid tours + exact marginals; (b) brute-force min tour cost; (c) exact dual, tight sets.
  B  Subdivision Lemma: core LP vs direct LP on the subdivided point.
  C  Q-kill graph n=27: 4-regular, 4-edge-connected, cotree bridges of sampled / hill-climbed spanning trees.
  D  SK-2 on E(2,1,1) (inner vertices): the five sets of the hand proof; then a full maximal laminar family.
  E  R(4/3), R(3/2) at extreme d by full enumeration of tours (float LP) on a handful of points.
  F  Lemma J: blocks by biconnected components (networkx), law by brute force.
  G  My test: compactified R on cores (all paths infinitely long).
Usage: python3 -I skeptic_T020_audit.py A B ...
"""
import sys, itertools, random, time
from fractions import Fraction as Fr
from math import gcd
import numpy as np
from scipy.optimize import linprog


# ------------------------------------------------------------------ common
def connected_mult(n, edges, F):
    p = list(range(n))
    def f(a):
        while p[a] != a:
            p[a] = p[p[a]]; a = p[a]
        return a
    for (u, v), m in zip(edges, F):
        if m:
            p[f(u)] = f(v)
    r = f(0)
    return all(f(v) == r for v in range(n))


def is_tour(n, edges, F):
    deg = [0] * n
    for (u, v), m in zip(edges, F):
        deg[u] += m; deg[v] += m
    return all(d % 2 == 0 and d > 0 for d in deg) and connected_mult(n, edges, F)


def all_tours(n, edges):
    """all connected Eulerian spanning multigraphs with multiplicities in {0,1,2}; plain brute force"""
    m = len(edges); lo = min(m, 11)
    inc = np.zeros((n, m), dtype=np.int64)
    for k, (u, v) in enumerate(edges):
        inc[u, k] += 1; inc[v, k] += 1
    low = np.array(list(itertools.product(range(3), repeat=lo)), dtype=np.int64)
    degl = low @ inc[:, :lo].T
    out = []
    for hi in itertools.product(range(3), repeat=m - lo):
        deg = degl + (inc[:, lo:] @ np.array(hi, dtype=np.int64) if m > lo else 0)
        ok = ((deg % 2) == 0).all(axis=1) & (deg > 0).all(axis=1)
        for row in low[ok]:
            F = tuple(int(t) for t in row) + tuple(hi)
            if connected_mult(n, edges, F):
                out.append(F)
    return out


def lp_min_t(A, b):
    """min t : A lam <= t b, sum lam = 1, lam >= 0.   A: rows x tours."""
    r, k = A.shape
    c = np.zeros(k + 1); c[-1] = 1
    Aub = np.hstack([A, -np.asarray(b, float)[:, None]])
    Aeq = np.ones((1, k + 1)); Aeq[0, -1] = 0
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(r), A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * (k + 1), method='highs')
    if res.status != 0:
        return None
    return res.fun


# ------------------------------------------------------------------ A
def env(l):
    """E(l1,l2,l3), l_k = number of EDGES of path k.  a_k = k, b_k = 3+k."""
    edges = [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)]; x = [Fr(1, 2)] * 6
    tri_opp = [2, 1, 0, 2, 1, 0]            # corner opposite to each triangle edge
    paths = []; nxt = 6
    for k in range(3):
        chain = [k] + list(range(nxt, nxt + l[k] - 1)) + [3 + k]; nxt += l[k] - 1
        idx = []
        for u, v in zip(chain, chain[1:]):
            idx.append(len(edges)); edges.append((u, v)); x.append(Fr(1))
        paths.append((chain, idx))
    return nxt, edges, x, tri_opp, paths


def partA():
    print("A. Theorem E")
    bad = 0; cnt = 0
    for l in itertools.product(range(1, 7), repeat=3):
        n, edges, x, tri_opp, paths = env(l)
        H = sum(Fr(1, t) for t in l); eps = 1 / (3 + 2 * H)
        tri = {frozenset(e): i for i, e in enumerate(edges[:6])}
        law = []
        for k in range(3):
            i, j = [t for t in range(3) if t != k]
            def base():
                F = [0] * len(edges)
                for t in (i, j):
                    for e in paths[t][1]:
                        F[e] = 1
                for e in paths[k][1]:
                    F[e] = 2
                return F
            def corner(F, side, c):      # the two triangle edges at corner c of triangle `side`
                o = 3 * side
                for d in range(3):
                    if d != c:
                        F[tri[frozenset((o + c, o + d))]] += 1
            def opp(F, side, c):         # the edge opposite corner c
                o = 3 * side
                d1, d2 = [d for d in range(3) if d != c]
                F[tri[frozenset((o + d1, o + d2))]] += 1
            for mth in range(l[k]):
                F = base(); F[paths[k][1][mth]] = 0; corner(F, 0, k); corner(F, 1, k); law.append((eps / l[k], F))
            F = base(); corner(F, 0, k); opp(F, 1, k); law.append((eps / l[k], F))
            F = base(); corner(F, 1, k); opp(F, 0, k); law.append((eps / l[k], F))
        ok = sum(p for p, F in law) == 1 and all(is_tour(n, edges, F) for p, F in law)
        ok &= all(sum(p * F[e] for p, F in law) == (1 + eps) * x[e] for e in range(len(edges)))
        ok &= all(F[e] <= 1 for p, F in law for e in range(6))
        # (c) dual
        cost = [None] * len(edges)
        for e in range(6):
            c = tri_opp[e]; cost[e] = H - Fr(1, l[c])
        for k in range(3):
            for e in paths[k][1]:
                cost[e] = Fr(1, l[k])
        Y = []
        for k in range(3):
            chain = paths[k][0]
            if l[k] >= 2:
                Y.append((frozenset(chain), Fr(1, l[k])))
                for m1 in range(1, l[k]):
                    for m2 in range(m1 + 1, l[k] + 1):
                        Y.append((frozenset(chain[m1:m2]), Fr(1, l[k] * (l[k] - 1))))
            else:
                Y += [(frozenset(chain), Fr(1, 2)), (frozenset([chain[0]]), Fr(1, 2)), (frozenset([chain[1]]), Fr(1, 2))]
        def sep(S, u, v): return (u in S) != (v in S)
        ok &= all(sum(x[e] for e, (u, v) in enumerate(edges) if sep(S, u, v)) == 2 and y > 0 for S, y in Y)
        ok &= all(sum(y for S, y in Y if sep(S, u, v)) == cost[e] for e, (u, v) in enumerate(edges))
        ok &= 2 * sum(y for S, y in Y) == 3 + 2 * H == sum(c * xe for c, xe in zip(cost, x))
        cnt += 1; bad += (not ok)
    print(f"   (a) law: tours valid, total 1, marginals = (1+eps) x exactly, no doubled 1/2-edge; (c) dual: sets tight, y>0, "
          f"c_e = sum y on support, 2 sum y = c.x = 3+2H:  {cnt} triples l in [1,6]^3, failures {bad}")
    for l in [(1, 1, 1), (1, 1, 2), (1, 2, 2), (2, 2, 2), (1, 1, 4), (1, 2, 4), (1, 3, 3), (2, 2, 3), (1, 1, 5), (1, 2, 3)]:
        n, edges, x, tri_opp, paths = env(l)
        L = 1
        for t in l:
            L = L * t // gcd(L, t)
        H = sum(Fr(1, t) for t in l)
        ci = [0] * len(edges)
        for e in range(6):
            ci[e] = int((H - Fr(1, l[tri_opp[e]])) * L)
        for k in range(3):
            for e in paths[k][1]:
                ci[e] = L // l[k]
        T = all_tours(n, edges)
        mn = min(sum(c * f for c, f in zip(ci, F)) for F in T)
        print(f"   (b) l={l} n={n}: {len(T)} tours (mult<=2), min cost = {Fr(mn, L)}  4+2H = {4 + 2 * H}  "
              f"{'OK' if Fr(mn, L) == 4 + 2 * H else '!!! MISMATCH'}; ratio {Fr(mn, L) / (3 + 2 * H)}", flush=True)


# ------------------------------------------------------------------ B
def core_lp(n, edges, x, D, ell, T=None):
    """Subdivision-Lemma LP on the core. D: list of edge indices (1-edges), ell: dict edge->length (float('inf') ok)"""
    T = T or all_tours(n, edges)
    A = np.array(T, dtype=float).T
    b = [float(v) for v in x]
    for e in D:
        th = 1.0 if ell[e] == float('inf') else 1 - 1 / ell[e]
        A[e] = A[e] + 2 * th * (A[e] == 0)
    return lp_min_t(A, b)


def subdivide(n, edges, x, ell):
    E2 = []; x2 = []; nn = n
    for e, (u, v) in enumerate(edges):
        k = ell.get(e, 1)
        chain = [u] + list(range(nn, nn + k - 1)) + [v]; nn += k - 1
        for a, b in zip(chain, chain[1:]):
            E2.append((a, b)); x2.append(x[e])
    return nn, E2, x2


def partB():
    print("B. Subdivision Lemma")
    n, edges, x, _, paths = env((1, 1, 1))
    T = all_tours(n, edges); D = [6, 7, 8]
    for l in [(1, 1, 1), (2, 3, 5), (1, 7, 50), (4, 4, 4), (10, 100, 1000)]:
        v = core_lp(n, edges, x, D, dict(zip(D, l)), T)
        H = sum(1 / t for t in l)
        print(f"   prism core, l={l}: core LP {v:.9f}  formula 1+1/(3+2H) = {1 + 1 / (3 + 2 * H):.9f}")
    v = core_lp(n, edges, x, D, {e: float('inf') for e in D}, T)
    print(f"   prism core, l=inf: {v:.9f} (4/3)")
    # other cores: C8 + matchings (Carr-Vempala class N=8), direct vs core
    N = 8
    for p in [(4, 5, 6, 7, 0, 1, 2, 3), (2, 5, 0, 7, 6, 1, 4, 3), (3, 6, 5, 0, 7, 2, 1, 4)]:
        edges = [(i, (i + 1) % N) for i in range(N)]; x = [Fr(1, 2)] * N
        for i in range(N):
            if p[i] > i:
                edges.append((i, p[i])); x.append(Fr(1))
        edges = [(min(e), max(e)) for e in edges]
        T = all_tours(N, edges)
        for ell in ({8: 3}, {8: 2, 10: 2}):
            n2, E2, x2 = subdivide(N, edges, x, ell)
            T2 = all_tours(n2, E2)
            direct = lp_min_t(np.array(T2, dtype=float).T, [float(v) for v in x2])
            core = core_lp(N, edges, x, list(ell), ell, T)
            print(f"   core C8+{p}, ell={ell}: direct rho_CV = {direct:.9f} ({len(T2)} tours), core LP = {core:.9f}  "
                  f"{'OK' if abs(direct - core) < 1e-7 else '!!! MISMATCH'}", flush=True)
        vinf = core_lp(N, edges, x, [8, 9, 10, 11], {e: float('inf') for e in (8, 9, 10, 11)}, T)
        print(f"        rho_inf(core, D=M) = {vinf:.9f}")


# ------------------------------------------------------------------ C
def qkill_graph(kind):
    if kind == 'prism':
        GE = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
    else:
        GE = [(i, 3 + j) for i in range(3) for j in range(3)]
    # truncation: vertex (v, slot) for each incidence
    slot = {}; nv = 0; tri = []
    for v in range(6):
        inc = [k for k, e in enumerate(GE) if v in e]
        ids = []
        for k in inc:
            slot[(v, k)] = nv; ids.append(nv); nv += 1
        tri += [(ids[0], ids[1]), (ids[1], ids[2]), (ids[0], ids[2])]
    E = list(tri)
    for k, (u, v) in enumerate(GE):
        w = nv; nv += 1
        E += [(slot[(u, k)], w)] * 2 + [(w, slot[(v, k)])] * 2
    return nv, E


def cotree_bridges(n, E, Tset):
    import networkx as nx
    mult = {}
    for k, e in enumerate(E):
        if k not in Tset:
            mult[e] = mult.get(e, 0) + 1
    K = nx.Graph(); K.add_nodes_from(range(n)); K.add_edges_from(mult)
    return sum(1 for e in nx.bridges(K) if mult.get(e, mult.get((e[1], e[0]))) == 1)


def kruskal(n, E, w):
    p = list(range(n))
    def f(a):
        while p[a] != a:
            p[a] = p[p[a]]; a = p[a]
        return a
    T = set()
    for k in sorted(range(len(E)), key=lambda k: w[k]):
        a, b = f(E[k][0]), f(E[k][1])
        if a != b:
            p[a] = b; T.add(k)
    return T


def partC():
    import networkx as nx
    print("C. Q-kill graphs")
    rng = random.Random(7)
    for kind in ('prism', 'K33'):
        n, E = qkill_graph(kind)
        deg = [sum((u == v0) + (v == v0) for u, v in E) for v0 in range(n)]
        Gc = nx.Graph()
        for u, v in E:
            if Gc.has_edge(u, v):
                Gc[u][v]['weight'] += 1
            else:
                Gc.add_edge(u, v, weight=1)
        cut, _ = nx.stoer_wagner(Gc)
        best = 99; hist = {}
        for it in range(6000):
            mode = it % 3
            w = [rng.random() + (0.0 if mode == 0 else (1.0 if (mode == 1) == (k < 18) else 0.0)) for k in range(len(E))]
            T = kruskal(n, E, w)
            b = cotree_bridges(n, E, T); hist[b] = hist.get(b, 0) + 1
            # hill climbing by random weight perturbations
            if it % 20 == 0:
                cur = b; wc = list(w)
                for _ in range(60):
                    w2 = list(wc)
                    for k in rng.sample(range(len(E)), 3):
                        w2[k] = rng.random() * 2
                    T2 = kruskal(n, E, w2); b2 = cotree_bridges(n, E, T2)
                    if b2 <= cur:
                        cur, wc = b2, w2
                hist[cur] = hist.get(cur, 0) + 1; b = min(b, cur)
            best = min(best, b)
        print(f"   {kind}: n={n}, |E|={len(E)}, degrees {set(deg)}, min cut {cut}; cotree bridges over 6000 random trees + "
              f"300 hill climbs: min = {best}, histogram {dict(sorted(hist.items()))};  q <= 1/2 + (1-min)/(2n) = {Fr(1,2) + Fr(1 - best, 2 * n)}", flush=True)


# ------------------------------------------------------------------ D
def partD():
    print("D. SK-2 on the envelope with inner vertices (2,1,1) [n=10], root r = inner vertex of P0 next to alpha0")
    # vertices: alpha_i = i, beta_i = 3+i, P0 inner: r=6, r'=7 ; P1 inner 8 ; P2 inner 9
    r, r2, v1, v2 = 6, 7, 8, 9
    E = [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)]
    for chain in ([0, 6, 7, 3], [1, 8, 4], [2, 9, 5]):
        for a, b in zip(chain, chain[1:]):
            E += [(a, b), (a, b)]
    n = 10; m = len(E)
    masks = np.arange(1 << m, dtype=np.int64)
    par = np.zeros((n, 1 << m), dtype=np.int8)
    for k, (u, v) in enumerate(E):
        bit = ((masks >> k) & 1).astype(np.int8)
        par[u] ^= bit; par[v] ^= bit
    even = masks[(par == 0).all(axis=0)]
    def conn_on(R, S):
        S = set(S); p = {v: v for v in S}
        def f(a):
            while p[a] != a:
                p[a] = p[p[a]]; a = p[a]
            return a
        for k, (u, v) in enumerate(E):
            if not (R >> k) & 1 and u in S and v in S:
                p[f(u)] = f(v)
        return len({f(v) for v in S}) == 1
    valid = [int(R) for R in even if conn_on(int(R), range(n))]
    def cutmask(S):
        return sum(1 << k for k, (u, v) in enumerate(E) if (u in S) != (v in S))
    S1 = set(range(n)) - {r, r2}; S2 = S1 - {0}; S3 = {1, 8, 4, 2, 9, 5}; P1 = {1, 8, 4}; P2 = {2, 9, 5}
    five = [S1, S2, S3, P1, P2]
    print("   cut sizes of S1,S2,S3,P1,P2:", [bin(cutmask(S)).count('1') for S in five], " valid R:", len(valid))
    okR = [R for R in valid if all(conn_on(R, S) for S in five)]
    h1 = [R for R in okR if R & cutmask({v1})]; h2 = [R for R in okR if R & cutmask({v2})]
    print(f"   R with F[S] connected on the five sets: {len(okR)}; hit star(v1): {len(h1)}, hit star(v2): {len(h2)}, "
          f"hit both: {len(set(h1) & set(h2))}   => p <= 1/2 iff 'hit both' = 0")
    # which of the 5 sets are needed?
    for drop in range(5):
        sub = [S for i, S in enumerate(five) if i != drop]
        ok2 = [R for R in valid if all(conn_on(R, S) for S in sub)]
        both = sum(1 for R in ok2 if R & cutmask({v1}) and R & cutmask({v2}))
        print(f"      without set #{drop + 1}: R hitting both inner stars: {both}")
    # full maximal laminar family containing the five; LP value with R1
    full = set(range(n))
    sides = []
    for bits in range(1, 1 << n):
        S = {v for v in range(n) if (bits >> v) & 1}
        if r in S or len(S) < 2 or S == full - {r}:
            continue
        if bin(cutmask(S)).count('1') == 4:
            sides.append(S)
    rng = random.Random(1)
    for rep in range(4):
        L = list(five)
        rng.shuffle(sides)
        for S in sides:
            if S not in L and all((S & B) in (set(), S, B) for B in L):
                L.append(S)
        okR = [R for R in valid if all(conn_on(R, S) for S in L)]
        rows = [cutmask({v}) for v in range(n)] + [cutmask(S) for S in L]
        A = np.array([[1.0 if R & cm else 0.0 for R in okR] for cm in rows])
        # max p: A lam >= p  <=>  min t=-p : -A lam <= t*1 ... use lp_min_t on (1-A): miss prob <= t
        miss = lp_min_t(1.0 - A, np.ones(len(rows)))
        okR0 = valid
        A0 = np.array([[1.0 if R & cm else 0.0 for R in okR0] for cm in rows])
        miss0 = lp_min_t(1.0 - A0, np.ones(len(rows)))
        print(f"   maximal laminar family #{rep} ({len(L)} non-trivial sets): p_L^R1 = {1 - miss:.6f}   (without R1: {1 - miss0:.6f})", flush=True)


# ------------------------------------------------------------------ E
def extreme_d(xu, mass):
    k = len(xu); res = set()
    for frac in range(k):
        others = [i for i in range(k) if i != frac]
        for full in itertools.product((0, 1), repeat=k - 1):
            d = [Fr(0)] * k
            for i, f in zip(others, full):
                d[i] = xu[i] * f
            rest = mass - sum(d)
            if 0 <= rest <= xu[frac]:
                d[frac] = rest; res.add(tuple(d))
    return sorted(res)


def r_point(name, n, edges, x, masses):
    T = np.array(all_tours(n, edges), dtype=float)
    for mu in masses:
        rho0 = 2 / (2 - float(mu)); worst = 0; cnt = 0; fails = []
        for u in range(n):
            idx = [k for k, e in enumerate(edges) if u in e]
            for d in extreme_d([x[k] for k in idx], mu):
                z = [float(v) for v in x]
                for k, dk in zip(idx, d):
                    z[k] -= float(dk)
                dead = [k for k in range(len(edges)) if z[k] < 1e-12]
                Tz = T[(T[:, dead] == 0).all(axis=1)] if dead else T
                live = [k for k in range(len(edges)) if k not in dead]
                v = lp_min_t(Tz[:, live].T, [z[k] for k in live])
                cnt += 1
                if v is None or v > rho0 + 1e-7:
                    fails.append((u, [str(t) for t in d], v))
                worst = max(worst, v if v is not None else 9)
        print(f"   {name} mu={mu}: {cnt} (u,d) pairs, {len(T)} tours, max t* = {worst:.9f}, rho0 = {rho0:.9f}, "
              f"{'all = rho0' if not fails else '!!! ' + str(fails[:3])}", flush=True)


def read_chp(path, n):
    Epairs = list(itertools.combinations(range(n), 2)); out = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith('c'):
                continue
            vals = [Fr(int(p.split('/')[0]), int(p.split('/')[1])) for p in line.split()]
            assert len(vals) == len(Epairs)
            out.append(([e for e, v in zip(Epairs, vals) if v > 0], [v for v in vals if v > 0]))
    return out


def partE():
    print("E. R(4/3), R(3/2) at extreme d, full tour enumeration (independent of column generation)")
    M = [Fr(1, 2), Fr(2, 3)]
    n, edges, x, _, _ = env((1, 1, 1)); r_point("prism", n, edges, x, M + [Fr(1, 4)])
    print("      (teeth: at mu=1/4 the prism must give 20/17 = %.9f > 8/7)" % (20 / 17))
    n, edges, x, _, _ = env((2, 2, 2)); r_point("E l=(2,2,2)", n, edges, x, M)
    n, edges, x, _, _ = env((1, 2, 3)); r_point("E l=(1,2,3)", n, edges, x, M)
    V = read_chp('/tmp/tsp/dl/vertices8.txt', 8)
    for i, (edges, x) in enumerate(V):
        if max(f.denominator for f in x) >= 3:
            r_point(f"CHP n=8 #{i} denoms {sorted(set(f.denominator for f in x))} m={len(edges)}", 8, edges, x, M)
    V = read_chp('/tmp/tsp/dl/vertices9.txt', 9)
    sel = [(i, v) for i, v in enumerate(V) if max(f.denominator for f in v[1]) >= 3 and len(v[0]) <= 14][:4]
    for i, (edges, x) in sel:
        r_point(f"CHP n=9 #{i} denoms {sorted(set(f.denominator for f in x))} m={len(edges)}", 9, edges, x, M)


# ------------------------------------------------------------------ F
def partF():
    import networkx as nx
    print("F. Lemma J: blocks by networkx biconnected components of the subdivided cotree; law by brute force")
    graphs = {'K5': (5, list(itertools.combinations(range(5), 2))),
              'octahedron': (6, [(i, j) for i, j in itertools.combinations(range(6), 2) if j - i != 3]),
              'prism 2x': (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)] + [(0, 3)] * 2 + [(1, 4)] * 2 + [(2, 5)] * 2),
              'K5 + doubled triangle (n=7)': (7, [(0, 1), (0, 1), (0, 2), (0, 2), (1, 2), (1, 2), (0, 3), (0, 4) if False else (1, 3), (2, 4), (3, 4), (3, 5), (3, 6), (4, 5), (4, 6), (5, 6), (5, 6)][:0] or None)}
    del graphs['K5 + doubled triangle (n=7)']
    for name, (n, E) in graphs.items():
        m = len(E); maxdev = 0; ntrees = 0; ncheck = 0; multiblock = 0
        cuts = []
        for bits in range(1, 1 << (n - 1)):
            cm = [k for k, (u, v) in enumerate(E) if ((bits >> u) & 1) != ((bits >> v) & 1)]
            if len(cm) == 4:
                cuts.append(set(cm))
        for comb in itertools.combinations(range(m), n - 1):
            if not connected_mult(n, E, [1 if k in comb else 0 for k in range(m)]):
                continue
            ntrees += 1
            Kidx = [k for k in range(m) if k not in comb]
            S = nx.Graph()
            for k in Kidx:
                u, v = E[k]; S.add_edge(('v', u), ('e', k)); S.add_edge(('e', k), ('v', v))
            mB = {}
            nb = 0
            blocks = []
            for comp in nx.biconnected_component_edges(S):
                comp = list(comp)
                ek = {a[1] for a, b in comp if a[0] == 'e'} | {b[1] for a, b in comp if b[0] == 'e'}
                nodes = {a for a, b in comp} | {b for a, b in comp}
                rank = len(comp) - len(nodes) + 1
                if rank >= 1:
                    nb += 1; blocks.append(ek)
                    for k in ek:
                        mB[k] = Fr(2 ** (rank - 1), 2 ** rank - 1)
            multiblock += nb >= 2
            # brute force: all even subgraphs of K, nonzero on every block, uniform
            elems = []
            for sub in itertools.product((0, 1), repeat=len(Kidx)):
                deg = [0] * n
                for s, k in zip(sub, Kidx):
                    if s:
                        deg[E[k][0]] ^= 1; deg[E[k][1]] ^= 1
                if any(deg):
                    continue
                R = {k for s, k in zip(sub, Kidx) if s}
                if all(R & B for B in blocks):
                    elems.append(R)
            for cm in cuts:
                hit = Fr(sum(1 for R in elems if R & cm), len(elems))
                form = Fr(1, 2) * sum(mB.get(k, 0) for k in cm if k in Kidx)
                maxdev = max(maxdev, abs(hit - form)); ncheck += 1
        print(f"   {name}: {ntrees} trees ({multiblock} with >= 2 non-trivial blocks), {len(cuts)} 4-cuts, {ncheck} (T,S) pairs: "
              f"max |Pr[hit] - (1/2) sum m_B| = {maxdev}", flush=True)


# ------------------------------------------------------------------ G
def compact_R(N, edges, x, D, mu, T):
    """compactified R on a core: every D-edge is an infinitely long 1-path.  Roots: core vertices (extreme d on delta(u);
    for a root D-edge with d_e>0 the omitted edge is put at the root: E mult_e <= t (1-d_e), E mult_e + 2 P0 <= t),
    and the middle of each D-path (E mult_e <= t (1-mu), E mult_e + 2 P0 <= t).  Returns list of (root, d, value)."""
    Tm = np.array(T, dtype=float); out = []
    def solve(zc, extra, dead):
        Tz = Tm[(Tm[:, dead] == 0).all(axis=1)] if dead else Tm
        rows = []; b = []
        for k in range(len(edges)):
            if k in dead:
                continue
            col = Tz[:, k]
            if k in D:
                rows.append(col + 2 * (col == 0)); b.append(1.0)
                if k in extra:
                    rows.append(col); b.append(extra[k])
            else:
                rows.append(col); b.append(zc[k])
        return lp_min_t(np.array(rows), b)
    for u in range(N):
        idx = [k for k, e in enumerate(edges) if u in e]
        for d in extreme_d([x[k] for k in idx], mu):
            zc = [float(v) for v in x]; extra = {}; dead = []
            for k, dk in zip(idx, d):
                if dk == 0:
                    continue
                if k in D:
                    extra[k] = float(1 - dk)
                else:
                    zc[k] -= float(dk)
                    if zc[k] < 1e-12:
                        dead.append(k)
            out.append((u, tuple(str(t) for t in d), solve(zc, extra, dead)))
    for e in D:
        out.append((('mid', e), (str(mu),), solve([float(v) for v in x], {e: float(1 - mu)}, [])))
    return out


def partG(Ns):
    sys.path.insert(0, __file__.rsplit('/', 1)[0])
    from craftsman_T011_cv_hunt import matchings, canon           # instance generator only
    print("G. compactified R (all matching edges = infinitely long 1-paths) on Carr-Vempala cores C_N + M")
    for N in Ns:
        classes = sorted(set(canon(p, N) for p in matchings(N)))
        t0 = time.time(); tested = 0; worst = {}; bad = []
        for p in classes:
            edges = [(i, (i + 1) % N) for i in range(N)]; x = [Fr(1, 2)] * N; D = []
            for i in range(N):
                if p[i] > i:
                    D.append(len(edges)); edges.append((i, p[i])); x.append(Fr(1))
            edges = [(min(e), max(e)) for e in edges]
            # subtour point?
            if min(sum(float(x[k]) for k, (u, v) in enumerate(edges) if ((S >> u) & 1) != ((S >> v) & 1))
                   for S in range(1, 1 << (N - 1))) < 2 - 1e-9:
                continue
            T = all_tours(N, edges); tested += 1
            rinf = core_lp(N, edges, x, D, {e: float('inf') for e in D}, T)
            for mu in (Fr(1, 2), Fr(2, 3)):
                rho0 = 2 / (2 - float(mu))
                res = compact_R(N, edges, x, D, mu, T)
                w = max((v if v is not None else 9.0) for _, _, v in res)
                worst[mu] = max(worst.get(mu, 0), w)
                for u, d, v in res:
                    if v is None or v > rho0 + 1e-7:
                        bad.append((p, str(mu), u, d, v))
            worst['rho_inf'] = max(worst.get('rho_inf', 0), rinf)
            if time.time() - t0 > 400:
                break
        print(f"   N={N}: {tested} cores (of {len(classes)} classes) [{time.time()-t0:.0f}s]: max rho_inf = {worst['rho_inf']:.9f}; "
              f"max compactified t* at mu=1/2: {worst[Fr(1,2)]:.9f} (rho0 1.333333333), at mu=2/3: {worst[Fr(2,3)]:.9f} (rho0 1.5); "
              f"violations: {len(bad)}", flush=True)
        for bb in bad[:12]:
            print("      !!!", bb, flush=True)


if __name__ == '__main__':
    parts = sys.argv[1:] or list("ABCDEF")
    for P in parts:
        if P == 'A': partA()
        elif P == 'B': partB()
        elif P == 'C': partC()
        elif P == 'D': partD()
        elif P == 'E': partE()
        elif P == 'F': partF()
        elif P.startswith('G'): partG([int(t) for t in P[1:].split(',')] if len(P) > 1 else [6, 8])
