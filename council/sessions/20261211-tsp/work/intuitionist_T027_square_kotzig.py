"""INTUITIONIST T027: square cores (1/2-edges = vertex-disjoint 4-cycles, 1-edges = perfect matching M).
Checks Theorem K: if no non-crossing transition system has a 2-cut in its trail graph (hypothesis H3), then there is a
law on Hamiltonian cycles of supp(x), each containing ALL 1-edges, with every 1/2-edge used with probability <= 2/3.
Also checks Lemma 1/2 (switching the squares of a spanning tree of the trail graph gives one cycle), Lemma 3
(|delta_H(S)| = 2 |delta_A(G)|), and compares rho_K = max(1, 2 theta*) with the Craftsman's rho_infinity.
Usage: python3 intuitionist_T027_square_kotzig.py r samples seed   (r = number of squares; samples=0: all matchings)
"""
import sys, random, itertools
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, __file__.rsplit('/', 1)[0])
try:
    from craftsman_T020_rhoinf import rho_core
except Exception as ex:
    rho_core = None; print("no craftsman rho_core:", ex)

r, samples, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); N = 4 * r; rng = random.Random(seed)
half = [(4 * k + i, 4 * k + (i + 1) % 4) for k in range(r) for i in range(4)]
PM = {0: ((0, 1), (2, 3)), 1: ((1, 2), (3, 0))}


def all_matchings(vs):
    if not vs:
        yield []; return
    a = vs[0]
    for i in range(1, len(vs)):
        for m in all_matchings(vs[1:i] + vs[i + 1:]):
            yield [(a, vs[i])] + m


def cut_values(one):
    """x(delta(S)) for all S containing vertex 0, S != V; returns (min, list of tight S masks)."""
    w = [(1 << a | 1 << b, 1) for a, b in half] + [(1 << a | 1 << b, 2) for a, b in one]  # doubled values
    best = 99; tight = []
    for S in range(1, 1 << N, 2):
        if S == (1 << N) - 1:
            continue
        v = 0
        for m, c in w:
            t = S & m
            if t and t != m:
                v += c
        if v < best:
            best = v
        if v == 4:
            tight.append(S)
    return best, tight


def cycles_of(one, T):
    """2-factor M + chosen PM of each square; returns comp[v] and number of cycles."""
    nb = [[] for _ in range(N)]
    for a, b in one:
        nb[a].append(b); nb[b].append(a)
    for k in range(r):
        for i, j in PM[T[k]]:
            nb[4 * k + i].append(4 * k + j); nb[4 * k + j].append(4 * k + i)
    comp = [-1] * N; c = 0
    for s in range(N):
        if comp[s] < 0:
            st = [s]; comp[s] = c
            while st:
                u = st.pop()
                for v in nb[u]:
                    if comp[v] < 0:
                        comp[v] = c; st.append(v)
            c += 1
    return comp, c


def trail_graph(one, T):
    comp, c = cycles_of(one, T)
    edges = []
    for k in range(r):
        (i, j), (p, q) = PM[T[k]]
        edges.append((comp[4 * k + i], comp[4 * k + p]))   # loop if equal
    return comp, c, edges


def mincut(c, edges):
    if c == 1:
        return 99
    best = 99
    for S in range(1, 1 << (c - 1)):
        v = sum(1 for a, b in edges if ((S >> a) ^ (S >> b)) & 1)
        best = min(best, v)
    return best


def random_spanning_tree(c, edges):
    idx = list(range(len(edges))); rng.shuffle(idx); par = list(range(c)); tree = []
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for k in idx:
        a, b = edges[k]; fa, fb = f(a), f(b)
        if fa != fb:
            par[fa] = fb; tree.append(k)
    return tree


def analyse(one):
    ham = []; h3 = True; minA = 99; l2fail = 0; l3fail = 0
    for T in itertools.product((0, 1), repeat=r):
        comp, c, edges = trail_graph(one, T)
        if c == 1:
            ham.append(T)
        mc = mincut(c, edges); minA = min(minA, mc)
        if mc < 3:
            h3 = False
        # Lemma 3 on one random cut
        if c > 1:
            S = rng.randrange(1, 1 << (c - 1))
            dA = sum(1 for a, b in edges if ((S >> a) ^ (S >> b)) & 1)
            side = [(S >> comp[v]) & 1 for v in range(N)]
            dH = sum(1 for a, b in half if side[a] != side[b]); dM = sum(1 for a, b in one if side[a] != side[b])
            l3fail += (dH != 2 * dA) or dM != 0
            # Lemma 2 on three random spanning trees
            for _ in range(3):
                tree = random_spanning_tree(c, edges)
                T2 = list(T)
                for k in tree:
                    T2[k] ^= 1
                l2fail += (len(tree) != c - 1) or cycles_of(one, T2)[1] != 1
    # LP: law on Hamiltonian transition systems, minimise the largest 1/2-edge probability
    theta = None
    if ham:
        m = len(ham); A = []
        for k in range(r):
            for bit in (0, 1):
                A.append([1.0 if T[k] == bit else 0.0 for T in ham] + [-1.0])
        res = linprog([0.0] * m + [1.0], A_ub=A, b_ub=[0.0] * len(A), A_eq=[[1.0] * m + [0.0]], b_eq=[1.0],
                      bounds=[(0, None)] * m + [(0, 1)], method='highs')
        theta = res.x[-1]
    return ham, h3, minA, theta, l2fail, l3fail


def is_vertex(one, tight):
    E = half + one; rows = []
    for v in range(N):
        rows.append([1 if v in e else 0 for e in E])
    for S in tight:
        rows.append([1 if ((S >> a) ^ (S >> b)) & 1 else 0 for a, b in E])
    return np.linalg.matrix_rank(np.array(rows, dtype=float)) == len(E)


hs = set((min(a, b), max(a, b)) for a, b in half)
if samples == 0:
    cands = (m for m in all_matchings(list(range(N))))
else:
    def gen():
        while True:
            p = list(range(N)); rng.shuffle(p); yield [(p[2 * i], p[2 * i + 1]) for i in range(N // 2)]
    cands = gen()
stat = Counter(); done = 0; viol = 0; l2 = l3 = 0; cmpfail = 0; worst = {}; seen = set(); tried = 0; ex_h3_vertex = None
for one in cands:
    tried += 1
    if samples and (done >= samples or tried > 400 * samples):
        break
    one = sorted((min(a, b), max(a, b)) for a, b in one)
    if any(e in hs for e in one) or tuple(one) in seen:
        continue
    mn, tight = cut_values(one)
    if mn < 4:
        continue
    seen.add(tuple(one)); done += 1
    ham, h3, minA, theta, a, b = analyse(one); l2 += a; l3 += b
    vert = is_vertex(one, tight)
    rk = None if theta is None else max(1.0, 2 * theta)
    rinf = None
    if rho_core is not None and (samples == 0 and r <= 2 or samples and done <= 60):
        LB, UB, nc = rho_core(N, half, one, 'inf'); rinf = UB
        if rk is not None and float(UB) > rk + 1e-7:
            cmpfail += 1
    key = ('H3' if h3 else f'minA={minA}', 'vertex' if vert else 'nonvertex')
    stat[key] += 1
    if theta is not None:
        worst[key] = max(worst.get(key, 0), theta)
    if h3 and (theta is None or theta > 2 / 3 + 1e-7):
        viol += 1; print("  !!! THEOREM K VIOLATED:", one, theta)
    if theta is not None and theta > 0.7:
        if rinf is None and rho_core is not None:
            rinf = rho_core(N, half, one, 'inf')[1]
        shapes = Counter()
        for T in itertools.product((0, 1), repeat=r):
            comp, c, edges = trail_graph(one, T)
            shapes[(c, tuple(sorted(tuple(sorted(e)) for e in edges if e[0] != e[1])))] += 1
        big = [k for k in shapes if k[0] == 4]
        print(f"  >>> theta*={theta:.6f} (> 2/3): M={one} vertex={vert} rho_inf={rinf} trail graphs with 4 nodes: {big}")
    if h3 and vert and ex_h3_vertex is None:
        ex_h3_vertex = (one, theta, rinf)
    if samples and done <= 12 or (samples == 0 and done <= 6):
        print(f"  M={one}  minA={minA} H3={h3} vertex={vert} #ham={len(ham)} theta*={None if theta is None else round(theta,6)}"
              f" rho_K={None if rk is None else round(rk,6)} rho_inf={rinf}")
print(f"r={r} squares (N={N}): {done} feasible square cores; Lemma 2 failures {l2}; Lemma 3 failures {l3};"
      f" Theorem K violations {viol}; rho_inf > rho_K: {cmpfail}")
for k in sorted(stat):
    print(f"   {k}: {stat[k]} cores, max theta* = {worst.get(k)}")
print("   first H3 vertex:", ex_h3_vertex)
