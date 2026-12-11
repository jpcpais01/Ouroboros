"""SKEPTIC audit turn (after T010).  Four independent small checks.  Float LPs (HiGHS), no certificates.
 A. Gluing at proper 4-cuts: a 2-children configuration where each cut is pairwise compatible in the sense of the
    gluing lemma of T009 (parent state "4 connected" in the piece, child state "split") and the glued graph is
    DISCONNECTED.  (So piece-local per-vertex states do not suffice for the multi-child induction.)
 B. rho_T(x) (doubling of 1/2-edges allowed) versus 2 - p*(2x) (tours inside 2x), by an independent Kelley
    cutting-plane code (pricing = cycle space of the support x MST of the quotient).
 C. Lemma B at finite n: Pr[deg_T(v) odd] for uniform trees of K5, octahedron (marginals (1-1/n)x).
 D. Repair R1 ("inside of every laminar set stays connected"): value of the laminar game with and without R1.
Usage: python3 skeptic_T012_audit.py [A] [B] [C] [D]
"""
import sys, itertools, random
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import intuitionist_T00X_cycle_removal as IC


def is_conn(n, edges):
    p = list(range(n))
    def f(a):
        while p[a] != a:
            p[a] = p[p[a]]; a = p[a]
        return a
    for (i, j) in edges:
        p[f(i)] = f(j)
    return len({f(v) for v in range(n)}) == 1


def mincut(n, E):
    return min(sum(1 for (i, j) in E if (S >> i & 1) != (S >> j & 1)) for S in range(1, 1 << (n - 1)))


# ---------------------------------------------------------------- A
def partA():
    print("A. multi-child gluing")
    # G: vertices a1,b1,a2,b2,x,y,z = 0..6.  K5 on {v1,v2,x,y,z} with v1 -> (a1,b1), v2 -> (a2,b2).
    a1, b1, a2, b2, x, y, z = range(7)
    E = [(a1, b1), (a1, b1), (a2, b2), (a2, b2), (a1, a2), (a1, x), (b1, y), (b1, z),
         (a2, x), (b2, y), (b2, z), (x, y), (y, z), (x, z)]
    deg = [sum(1 for e in E if v in e) for v in range(7)]
    print("   G: degrees", deg, " min cut", mincut(7, E),
          " |delta{a1,b1}| =", sum(1 for (i, j) in E if (i in (a1, b1)) != (j in (a1, b1))),
          " |delta{a2,b2}| =", sum(1 for (i, j) in E if (i in (a2, b2)) != (j in (a2, b2))))
    # parent piece B = K5 on v1,v2,x,y,z (0..4); tour F_B = K5 minus triangle xyz
    v1, v2, X, Y, Z = range(5)
    FB = [(v1, v2), (v1, X), (v1, Y), (v1, Z), (v2, X), (v2, Y), (v2, Z)]
    dB = [sum(1 for e in FB if v in e) for v in range(5)]
    def minus(F, v, n):
        idx = {w: k for k, w in enumerate([u for u in range(n) if u != v])}
        return n - 1, [(idx[i], idx[j]) for (i, j) in F if v not in (i, j)]
    print("   parent tour F_B: degrees", dB, "connected", is_conn(5, FB),
          "| F_B - v1 connected:", is_conn(*minus(FB, v1, 5)), "| F_B - v2 connected:", is_conn(*minus(FB, v2, 5)))
    # child piece = doubled triangle (r,a,b); tour = remove digon ab ; F - r = {a},{b} split
    Fc = [(0, 1), (0, 1), (0, 2), (0, 2)]
    print("   child tour (doubled triangle minus digon ab): connected", is_conn(3, Fc),
          "| F_c - r connected:", is_conn(*minus(Fc, 0, 3)), "(split, pairing {2 edges to a | 2 edges to b})")
    F = [(a1, a2), (a1, x), (a2, x), (b1, y), (b1, z), (b2, y), (b2, z)]
    dF = [sum(1 for e in F if v in e) for v in range(7)]
    print("   glued F = G - triangle(xyz) - digon(a1b1) - digon(a2b2): degrees", dF, " connected:", is_conn(7, F))
    # gluing ONE child only is fine (as the lemma says):
    # expand v1 only: vertices a1,b1,v2,x,y,z
    A1, B1, V2, x_, y_, z_ = range(6)
    F1 = [(A1, V2), (A1, x_), (B1, y_), (B1, z_), (V2, x_), (V2, y_), (V2, z_)]
    print("   glue child 1 only: connected", is_conn(6, F1), "| but now F - v2 connected:", is_conn(*minus(F1, V2, 6)),
          " <- the outer state at v2 CHANGED from '4 connected' to '4 split'")


# ---------------------------------------------------------------- B
def support(n, E):
    """simple support edges with multiplicity (1 or 2)"""
    mult = {}
    for e in E:
        mult[e] = mult.get(e, 0) + 1
    Es = sorted(mult)
    return Es, [mult[e] for e in Es]


def tight_sets(n, E):
    out = []
    for S in range(1, 1 << (n - 1)):
        if sum(1 for (i, j) in E if (S >> i & 1) != (S >> j & 1)) == 4:
            out.append(S)
    return out


def price(n, Es, cap, c, cyc, allow_double_half):
    """min cost connected Eulerian spanning multigraph, multiplicities <= 2 (<= cap[e] if not allow_double_half)"""
    best = None
    m = len(Es)
    order = sorted(range(m), key=lambda k: c[k])
    for O in cyc:
        p = list(range(n))
        def f(a):
            while p[a] != a:
                p[a] = p[p[a]]; a = p[a]
            return a
        cost = 0.0
        for k in range(m):
            if O >> k & 1:
                cost += c[k]; p[f(Es[k][0])] = f(Es[k][1])
        mlt = [1 if O >> k & 1 else 0 for k in range(m)]
        for k in order:
            if O >> k & 1: continue
            if not allow_double_half and cap[k] < 2: continue
            a, b = f(Es[k][0]), f(Es[k][1])
            if a != b:
                p[a] = b; cost += 2 * c[k]; mlt[k] = 2
        if len({f(v) for v in range(n)}) != 1: continue
        if best is None or cost < best[0] - 1e-12:
            best = (cost, mlt)
    return best


def game(n, E, allow_double_half, cuts=None, tol=1e-9):
    Es, cap = support(n, E)
    cyc = IC.cycle_space(n, Es)
    T = tight_sets(n, E) if cuts is None else cuts
    cross = np.array([[1.0 if (S >> i & 1) != (S >> j & 1) else 0.0 for (i, j) in Es] for S in T])  # cuts x edges
    cols = []
    w = np.full(len(T), 0.5 / len(T))
    for it in range(500):
        c = cross.T @ w
        v, mlt = price(n, Es, cap, c, cyc, allow_double_half)
        cols.append(cross @ np.array(mlt, dtype=float))
        A = np.array(cols)  # tours x cuts ; max t : t <= A w, sum w = 1/2
        k = len(T)
        res = linprog(np.r_[np.zeros(k), -1.0], A_ub=np.hstack([-A, np.ones((len(cols), 1))]), b_ub=np.zeros(len(cols)),
                      A_eq=np.r_[np.ones(k), 0.0][None, :], b_eq=[0.5], bounds=[(0, None)] * k + [(None, None)], method='highs')
        t = -res.fun; w = res.x[:k]
        c = cross.T @ w
        v, mlt = price(n, Es, cap, c, cyc, allow_double_half)
        if t - v < tol:
            return t, [(m_, Es) for m_ in [mlt]]
    return t, None


def cv_graph(partner):
    N = len(partner)
    E = [(min(i, (i + 1) % N), max(i, (i + 1) % N)) for i in range(N)]
    for i, j in enumerate(partner):
        if i < j: E += [(i, j), (i, j)]
    return N, sorted(E)


def partB():
    print("B. rho_T (doubling allowed) vs 2 - p* (inside 2x), independent code")
    for name, partner in [("CV N=12 (2,7,0,9,10,11,8,1,6,3,4,5)", (2, 7, 0, 9, 10, 11, 8, 1, 6, 3, 4, 5)),
                          ("CV N=12 (4,6,8,9,0,10,1,11,2,3,5,7)", (4, 6, 8, 9, 0, 10, 1, 11, 2, 3, 5, 7))]:
        n, E = cv_graph(partner)
        a, _ = game(n, E, True); b, _ = game(n, E, False)
        print(f"   {name}: min cut {mincut(n, E)}  rho_T = {a:.6f} ~ {Fr(a).limit_denominator(300)}   "
              f"2-p* = {b:.6f} ~ {Fr(b).limit_denominator(300)}   diff = {b - a:.6f}")
    for n in range(3, 8):
        worst = (0, None); cnt = 0; strict = 0
        for M in IC.all_mult(n):
            E = IC.edges_from_mult(M)
            if mincut(n, E) < 4: continue
            cnt += 1
            a, _ = game(n, E, True); b, _ = game(n, E, False)
            if b - a > 1e-7:
                strict += 1
                if b - a > worst[0]: worst = (b - a, M, a, b)
        print(f"   exhaustive n={n}: {cnt} 4-ec multigraphs, {strict} with rho_T < 2-p*", "" if not strict else worst)


# ---------------------------------------------------------------- C
def partC():
    print("C. Lemma B at finite n (uniform = max-entropy by symmetry, marginals (1-1/n)x)")
    for name, n, E in [("K5", 5, list(itertools.combinations(range(5), 2))),
                       ("octahedron", 6, [e for e in itertools.combinations(range(6), 2) if e[1] - e[0] != 3])]:
        odd = tot = 0
        for T in itertools.combinations(E, n - 1):
            if is_conn(n, T):
                tot += 1; odd += sum(1 for e in T if 0 in e) % 2
        q = 2 * (n - 1) / n - 1
        print(f"   {name}: trees {tot}, Pr[deg(v) odd] = {Fr(odd, tot)} = {odd / tot:.4f}  "
              f"(claimed bound 0.5677; corrected bound (1+exp(-2*{q:.3f}))/2 = {(1 + np.exp(-2 * q)) / 2:.4f})")


# ---------------------------------------------------------------- D
def laminar_family(n, T, rng):
    T = T[:]; rng.shuffle(T)
    L = [1 << v for v in range(n - 1)]
    for S in T:
        if S in L: continue
        if all((S & A) in (0, S, A) for A in L): L.append(S)
    return L


def lam_value(n, E, L, R1):
    m = len(E); full = (1 << m) - 1
    em = []
    for S in L:
        em.append(sum(1 << k for k, (i, j) in enumerate(E) if (S >> i & 1) != (S >> j & 1)))
    pats = set()
    for R in IC.cycle_space(n, E):
        if not IC.connected(n, E, full ^ R): continue
        if R1:
            ok = True
            for S in L:
                if S & (S - 1) == 0 or S == (1 << (n - 1)) - 1: continue   # singletons; top set V - root needs no gluing
                vs = [v for v in range(n) if S >> v & 1]; idx = {v: k for k, v in enumerate(vs)}
                Fin = [(idx[i], idx[j]) for k, (i, j) in enumerate(E) if not (R >> k & 1) and i in idx and j in idx]
                if not is_conn(len(vs), Fin): ok = False; break
            if not ok: continue
        pats.add(tuple(1 if (R & e_) else 0 for e_ in em))
    P = np.array(sorted(pats), dtype=float).T
    k = P.shape[1]
    res = linprog(np.r_[np.zeros(k), -1.0], A_ub=np.hstack([-P, np.ones((P.shape[0], 1))]), b_ub=np.zeros(P.shape[0]),
                  A_eq=np.r_[np.ones(k), 0.0][None, :], b_eq=[1.0], bounds=[(0, None)] * k + [(None, None)], method='highs')
    return -res.fun


def envelope(a, b, c):
    # two triangles (single edges) joined by three paths of doubled edges with a,b,c inner vertices
    E = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]; nxt = 6
    for t, k in enumerate((a, b, c)):
        prev = t
        for _ in range(k):
            E += [(prev, nxt), (prev, nxt)]; prev = nxt; nxt += 1
        E += [(min(prev, 3 + t), max(prev, 3 + t))] * 2
    return nxt, E


def relabel(n, E, root):
    perm = list(range(n)); perm[root], perm[n - 1] = perm[n - 1], perm[root]
    return [(min(perm[i], perm[j]), max(perm[i], perm[j])) for (i, j) in E]


def partD():
    print("D. laminar game: p_L = max_mu min_{S in L} Pr[hit], all valid R  vs  R1 (F[S] connected for all S in L)")
    rng = random.Random(7)
    inst = [("prism E(0,0,0)",) + envelope(0, 0, 0), ("E(0,0,1)",) + envelope(0, 0, 1), ("E(1,1,1)",) + envelope(1, 1, 1),
            ("E(0,1,1)",) + envelope(0, 1, 1)]
    for name, n, E0 in inst:
        worst = None
        for root in range(n):
            E = relabel(n, E0, root); T = tight_sets(n, E)
            for rep in range(4):
                L = laminar_family(n, T, rng)
                v0 = lam_value(n, E, L, False); v1 = lam_value(n, E, L, True)
                if worst is None or v0 - v1 > worst[0]: worst = (v0 - v1, v0, v1, root, len(L))
        allv = IC.pstar(n, E0)[0]
        print(f"   {name}: p* (all 4-cuts) = {allv:.5f};  worst (root, L) for R1: p_L = {worst[1]:.5f}, with R1 = {worst[2]:.5f}"
              f"  loss {worst[0]:.5f}  (root {worst[3]}, |L| = {worst[4]})")


if __name__ == '__main__':
    todo = sys.argv[1:] or ['A', 'B', 'C', 'D']
    if 'A' in todo: partA()
    if 'C' in todo: partC()
    if 'B' in todo: partB()
    if 'D' in todo: partD()
