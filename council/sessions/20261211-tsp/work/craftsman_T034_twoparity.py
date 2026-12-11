"""CRAFTSMAN T034: independent exact test of HERETIC T031 (no code shared with heretic_T027_twoparity.py).

Theorem 1 (two-parity lemma).  z is s-t feasible (z(delta S) >= 1 if S separates s,t, >= 2 otherwise)  <=>  for every even W and
   every cost c >= 0:   minjoin_c(W) + minjoin_c(W ^ {s,t}) <= c.z .
Theorem 2.  c metric, T a minimum spanning tree, C = T + min odd(T)-join, P = T + min (odd(T)^{s,t})-join:
   c(P) + c(C) <= 3 LP_path(c; s, t)     (LP_path = min c.z over s-t feasible z, no degree equations: the weakest LP).
Lemma N.  For every spanning tree T of G with cotree K: max over laws on even subgraphs R of K of min over NON-BRIDGES e of K
   of Pr[e in R]  is >= 2/3.

Everything is exact: integer costs, rational z (float LP vertex rounded, then feasibility re-checked on ALL cuts with Fractions),
LP value certified by a rational dual (weights on cuts, re-checked), joins by Floyd-Warshall + exact matching DP, Lemma N
by certify_maxmin (rational law and rational dual).
Usage: python3 craftsman_T034_twoparity.py thm 200 1      |  python3 craftsman_T034_twoparity.py lemmaN
"""
import sys, itertools, random, json
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
from scipy.optimize import linprog


def edges_of(n):
    return list(itertools.combinations(range(n), 2))


def cuts_of(n, s, t):
    """all S with 0 not in S?  no: all proper nonempty S containing vertex n-1 excluded -> one side per cut; rhs 1 or 2"""
    out = []
    for m in range(1, 1 << (n - 1)):                 # S = subsets not containing vertex n-1
        rhs = 1 if ((m >> s) & 1) != ((m >> t) & 1) else 2
        out.append((m, rhs))
    return out


def crossing(m, E):
    return [k for k, (a, b) in enumerate(E) if ((m >> a) & 1) != ((m >> b) & 1)]


def feasible(n, E, z, s, t):
    return all(z[k] >= 0 for k in range(len(E))) and all(sum(z[k] for k in crossing(m, E)) >= rhs for m, rhs in cuts_of(n, s, t))


def floyd(n, E, c):
    d = [[0 if i == j else None for j in range(n)] for i in range(n)]
    for k, (a, b) in enumerate(E):
        d[a][b] = d[b][a] = c[k]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] is not None and d[k][j] is not None and (d[i][j] is None or d[i][k] + d[k][j] < d[i][j]):
                    d[i][j] = d[i][k] + d[k][j]
    return d


def minjoin(d, Wmask, memo):
    """min cost W-join = min perfect matching of W in the shortest-path closure (c >= 0)"""
    if Wmask == 0:
        return 0
    if Wmask in memo:
        return memo[Wmask]
    i = (Wmask & -Wmask).bit_length() - 1; rest = Wmask & ~(1 << i); best = None; r = rest
    while r:
        j = (r & -r).bit_length() - 1; r &= r - 1
        v = d[i][j] + minjoin(d, rest & ~(1 << j), memo)
        if best is None or v < best:
            best = v
    memo[Wmask] = best
    return best


def lp_path(n, E, c, s, t):
    """returns (z rational feasible, U = c.z, L = certified lower bound) for min c.z over s-t feasible z"""
    cuts = cuts_of(n, s, t); m = len(E)
    A = np.zeros((len(cuts), m)); b = np.zeros(len(cuts))
    for i, (S, rhs) in enumerate(cuts):
        A[i, crossing(S, E)] = 1; b[i] = rhs
    res = linprog(np.array(c, dtype=float), A_ub=-A, b_ub=-b, bounds=[(0, None)] * m, method='highs-ds')
    assert res.status == 0
    z = None
    for den in (2, 6, 12, 60, 420, 10**4):
        zz = [Fr(float(v)).limit_denominator(den) for v in res.x]
        if feasible(n, E, zz, s, t):
            z = zz; break
    assert z is not None
    U = sum(ci * zi for ci, zi in zip(c, z))
    y = np.clip(-res.ineqlin.marginals, 0, None); L = None
    for den in (2, 6, 12, 60, 420, 10**4):
        yy = [Fr(float(v)).limit_denominator(den) if v > 1e-9 else Fr(0) for v in y]
        load = [Fr(0)] * m
        for i, (S, rhs) in enumerate(cuts):
            if yy[i]:
                for k in crossing(S, E):
                    load[k] += yy[i]
        scale = min([Fr(1)] + [Fr(c[k]) / load[k] for k in range(m) if load[k] > c[k]])       # make it dual feasible
        if any(load[k] > 0 and c[k] == 0 for k in range(m)):
            continue
        Lc = scale * sum(yy[i] * rhs for i, (S, rhs) in enumerate(cuts))
        if L is None or Lc > L:
            L = Lc
        if L == U:
            break
    return z, U, L


def mst(n, E, c, rng):
    order = sorted(range(len(E)), key=lambda k: (c[k], rng.random())); par = list(range(n)); T = []

    def find(v):
        while par[v] != v:
            par[v] = par[par[v]]; v = par[v]
        return v
    for k in order:
        a, b = find(E[k][0]), find(E[k][1])
        if a != b:
            par[a] = b; T.append(k)
    return T


def best_tours(n, d, s, t):
    """exact OPT of the Hamiltonian cycle and of the Hamiltonian s-t path in the metric d (brute force, n <= 8)"""
    others = [v for v in range(n) if v not in (s, t)]; bp = None; bc = None
    for perm in itertools.permutations(others):
        p = (s,) + perm + (t,); v = sum(d[p[i]][p[i + 1]] for i in range(n - 1))
        bp = v if bp is None or v < bp else bp
    rest = list(range(1, n))
    for perm in itertools.permutations(rest):
        p = (0,) + perm + (0,); v = sum(d[p[i]][p[i + 1]] for i in range(n))
        bc = v if bc is None or v < bc else bc
    return bp, bc


def run_thm(reps, seed):
    rng = random.Random(seed); st = Counter(); maxr1 = Fr(0); maxr2 = Fr(0); maxpq = Fr(0); eq1 = eq2 = 0; conv_ok = conv_tot = 0
    for rep in range(reps):
        n = rng.choice([5, 6, 7]); E = edges_of(n); m = len(E)
        s, t = rng.sample(range(n), 2)
        kind = rng.choice(['metric', 'graphic', 'euclid'])
        if kind == 'metric':
            raw = [rng.randint(1, 20) for _ in E]
        elif kind == 'graphic':
            raw = [1 if rng.random() < 0.5 else 1000 for _ in E]
        else:
            pts = [(rng.randint(0, 30), rng.randint(0, 30)) for _ in range(n)]
            raw = [int(round(100 * ((pts[a][0] - pts[b][0]) ** 2 + (pts[a][1] - pts[b][1]) ** 2) ** 0.5)) + 1 for a, b in E]
        d = floyd(n, E, raw); c = [d[a][b] for a, b in E]                       # metric closure, integers
        z, Uv, Lv = lp_path(n, E, c, s, t)
        st['instances'] += 1; st['LP value certified exactly (L == U)'] += (Lv == Uv)
        # ---- Theorem 2 with one tree and two joins
        T = mst(n, E, c, rng); deg = [0] * n
        for k in T:
            deg[E[k][0]] ^= 1; deg[E[k][1]] ^= 1
        W = sum(1 << v for v in range(n) if deg[v]); memo = {}
        cT = sum(c[k] for k in T); jc = minjoin(d, W, memo); jp = minjoin(d, W ^ (1 << s) ^ (1 << t), memo)
        lhs = 2 * cT + jc + jp
        assert cT <= Uv, "MST above c.z"
        if lhs > 3 * Uv:
            st['THEOREM 2 VIOLATED (against c.z, z feasible)'] += 1
        if Lv is not None and lhs > 3 * Lv:
            st['thm 2 not certified against the dual bound'] += 1
        maxr2 = max(maxr2, Fr(lhs) / Uv); eq2 += (lhs == 3 * Uv)
        bp, bc = best_tours(n, d, s, t)
        maxpq = max(maxpq, Fr(bp + bc) / Uv); st['OPT_P + OPT_C > 3 c.z'] += (bp + bc > 3 * Uv); st['q = OPT_C/LP < 1 (Lemma B)'] += (bc < Uv)
        st['2p + q > 4'] += (2 * bp + bc > 4 * Uv)
        # ---- Theorem 1, 'only if': this z, ALL even W, several costs (support form: arbitrary c >= 0, zeros included)
        costs = [c, raw]
        for _ in range(4):
            costs.append([rng.choice([0, 0, 1, 2, 3, 7]) for _ in E])
        for S, rhs in rng.sample(cuts_of(n, s, t), 4):
            cr = set(crossing(S, E)); costs.append([1 if k in cr else 0 for k in range(m)])
        for cc in costs:
            dd = floyd(n, E, cc); memo = {}; cz = sum(ci * zi for ci, zi in zip(cc, z))
            for Wm in range(1 << n):
                if bin(Wm).count('1') % 2:
                    continue
                v = minjoin(dd, Wm, memo) + minjoin(dd, Wm ^ (1 << s) ^ (1 << t), memo)
                st['(z, c, W) triples'] += 1
                if v > cz:
                    st['THEOREM 1 VIOLATED'] += 1
                if cz > 0:
                    maxr1 = max(maxr1, Fr(v) / cz)
                eq1 += (v == cz)
        # ---- Theorem 1, 'if': an infeasible z' must be refuted by the W and the cut cost of the proof
        zb = list(z); k = rng.choice([k for k in range(m) if z[k] > 0]); zb[k] = z[k] - Fr(1, rng.choice([2, 3, 4, 10])) * z[k]
        if not feasible(n, E, zb, s, t):
            conv_tot += 1; found = False
            for S, rhs in cuts_of(n, s, t):
                cr = crossing(S, E)
                if sum(zb[j] for j in cr) < rhs:
                    cc = [0] * m
                    for j in cr:
                        cc[j] = 1
                    dd = floyd(n, E, cc); czb = sum(zb[j] for j in cr); memo = {}
                    inS = [v for v in range(n) if (S >> v) & 1]; out = [v for v in range(n) if not (S >> v) & 1]
                    if rhs == 1:
                        a = s if (S >> s) & 1 else t; other = [v for v in range(n) if ((S >> v) & 1) != ((S >> a) & 1)][0]
                        Wm = (1 << a) | (1 << other)
                    else:
                        Wm = (1 << inS[0]) | (1 << out[0])
                    v = minjoin(dd, Wm, memo) + minjoin(dd, Wm ^ (1 << s) ^ (1 << t), memo)
                    if v > czb:
                        found = True; break
            conv_ok += found
    print(f"seed {seed}: {dict(st)}")
    print(f"   Theorem 1: max (J_W + J_W')/c.z = {maxr1} ; equalities {eq1}.   Converse: {conv_ok}/{conv_tot} infeasible z refuted by the proof's (W, cut cost).")
    print(f"   Theorem 2: max (c(P)+c(C))/LP = {maxr2} = {float(maxr2):.6f} ; equalities {eq2} ; max (OPT_P+OPT_C)/LP = {maxpq} = {float(maxpq):.6f}", flush=True)


def run_lemmaN():
    import networkx as nx
    from craftsman_T011_core import certify_maxmin
    rng = random.Random(7)
    graphs = [("K5", [(a, b) for a, b in itertools.combinations(range(5), 2)]), ("K6", list(itertools.combinations(range(6), 2))),
              ("K33", [(a, b) for a in range(3) for b in range(3, 6)]),
              ("prism G = 2x (4-regular)", [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)] + [(i, i + 3) for i in range(3)] * 2),
              ("K4 doubled", list(itertools.combinations(range(4), 2)) * 2),
              ("Petersen", list(nx.petersen_graph().edges())), ("cube", list(nx.convert_node_labels_to_integers(nx.hypercube_graph(3)).edges()))]
    for _ in range(6):
        n = rng.choice([6, 7, 8]); H = nx.random_regular_graph(4, n, seed=rng.randrange(10**6))
        graphs.append((f"random 4-regular n={n}", list(H.edges())))
    for name, El in graphs:
        n = 1 + max(max(e) for e in El); m = len(El); vals = Counter(); ntree = 0; below = 0
        MG = nx.MultiGraph(); MG.add_nodes_from(range(n))
        for k, (a, b) in enumerate(El):
            MG.add_edge(a, b, key=k)
        combos = itertools.combinations(range(m), n - 1)
        trees = []
        for cmb in combos:
            par = list(range(n)); ok = True

            def find(v):
                while par[v] != v:
                    par[v] = par[par[v]]; v = par[v]
                return v
            for k in cmb:
                a, b = find(El[k][0]), find(El[k][1])
                if a == b:
                    ok = False; break
                par[a] = b
            if ok:
                trees.append(cmb)
        if len(trees) > 1500:
            trees = rng.sample(trees, 1500)
        for cmb in trees:
            Kidx = [k for k in range(m) if k not in cmb]
            K = nx.MultiGraph(); K.add_nodes_from(range(n))
            for k in Kidx:
                K.add_edge(El[k][0], El[k][1], key=k)
            simple = nx.Graph(K); mult = Counter((min(a, b), max(a, b)) for a, b, _ in K.edges(keys=True))
            br = set(e if e[0] < e[1] else (e[1], e[0]) for e in nx.bridges(simple)); br = set(e for e in br if mult[e] == 1)
            nonb = [k for k in Kidx if (min(El[k]), max(El[k])) not in br]
            ntree += 1
            if not nonb:
                vals['no non-bridge'] += 1; continue
            # even subgraphs of K: GF(2) cycle space by brute force over a basis from a spanning forest
            forest = set(); par = list(range(n))

            def find2(v):
                while par[v] != v:
                    par[v] = par[par[v]]; v = par[v]
                return v
            basis = []
            adj = {v: [] for v in range(n)}
            for k in Kidx:
                a, b = El[k]
                if find2(a) != find2(b):
                    par[find2(a)] = find2(b); forest.add(k); adj[a].append((b, k)); adj[b].append((a, k))
            for k in Kidx:
                if k in forest:
                    continue
                a, b = El[k]; prev = {a: None}; stack = [a]                    # path a -> b in the forest
                while stack:
                    v = stack.pop()
                    for w, kk in adj[v]:
                        if w not in prev:
                            prev[w] = (v, kk); stack.append(w)
                cyc = {k}; v = b
                while prev[v] is not None:
                    cyc ^= {prev[v][1]}; v = prev[v][0]
                basis.append(cyc)
            cols = []
            for bits in itertools.product((0, 1), repeat=len(basis)):
                R = set()
                for bsel, cyc in zip(bits, basis):
                    if bsel:
                        R ^= cyc
                cols.append([1 if k in R else 0 for k in nonb])
            A = np.unique(np.array(cols, dtype=np.int64).T, axis=1)
            LB, UB, _, _ = certify_maxmin(A)
            assert LB == UB
            vals[str(LB)] += 1; below += LB < Fr(2, 3)
        print(f"{name:28s} n={n} m={m}: {ntree} trees; Lemma N violations (value < 2/3): {below}; values of max min Pr: "
              + ", ".join(f"{a}: {c}" for a, c in sorted(vals.items())), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'thm':
        run_thm(int(sys.argv[2]), int(sys.argv[3]))
    else:
        run_lemmaN()
