"""VISIONARY T034: is there ONE boundary law nu at a tight cut of four half-edges that serves several inner
pieces at once (interface not typed by the inside), for a given outer piece, and at which ratio rho?
Pieces: triangle with doubled half-edges (= doubled-edge chain piece), K5/2, octahedron/2.
A piece has a marked vertex s with four half-edges h1..h4 (the contracted tight set or its complement).
 inner role: root = s (tours F with F - s connected and F[S] connected for tight S not containing s)
 outer role: root = another vertex r.
LP: minimise rho s.t. one law nu on boundary multisets (m1..m4), and for each piece a law on its hierarchical
tours with boundary law nu and E mult_e <= rho x_e on every edge.   Float HiGHS, exact enumeration.
"""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix, vstack, hstack

def tight_sets(n, edges, root):
    out = []
    for mask in range(1, 1 << n):
        if mask >> root & 1: continue
        if bin(mask).count('1') < 2: continue
        cut = sum(x for (u, v, x) in edges if ((mask >> u) ^ (mask >> v)) & 1)
        if abs(cut - 2) < 1e-9: out.append(mask)
    return out

def connected(n, edges, mult, mask):
    verts = [v for v in range(n) if mask >> v & 1]
    par = {v: v for v in verts}
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for (u, v, x), m in zip(edges, mult):
        if m and (mask >> u & 1) and (mask >> v & 1):
            par[f(u)] = f(v)
    return len({f(v) for v in verts}) == 1

def tours(n, edges, root):
    E = len(edges)
    grid = np.array(list(itertools.product(range(3), repeat=E)), dtype=np.int8)
    inc = np.zeros((E, n), dtype=np.int8)
    for i, (u, v, x) in enumerate(edges):
        inc[i, u] += 1; inc[i, v] += 1
    deg = grid @ inc
    ok = ((deg % 2) == 0).all(axis=1) & (deg > 0).all(axis=1)
    cand = grid[ok]
    ts = tight_sets(n, edges, root)
    full = (1 << n) - 1
    res = []
    for mult in cand:
        if not connected(n, edges, mult, full): continue
        if all(connected(n, edges, mult, S) for S in ts): res.append(mult)
    return np.array(res), ts

def triangle(group):           # s=0, a=1, a'=2 ; group = the two labels going to a
    g = sorted(group); o = sorted(set(range(4)) - set(g))
    to = {g[0]: 1, g[1]: 1, o[0]: 2, o[1]: 2}
    edges = [(0, to[i], .5) for i in range(4)] + [(1, 2, 1.0)]
    return 3, edges
def k5():
    edges = [(0, i + 1, .5) for i in range(4)] + [(i, j, .5) for i in range(1, 5) for j in range(i + 1, 5)]
    return 5, edges
def octa(anti):                # s=0, antipode 5, equator 1..4 ; anti = label pair that is antipodal with h1.. (0-based labels)
    a = sorted(anti); o = sorted(set(range(4)) - set(a))
    cyc = [a[0], o[0], a[1], o[1]]                 # equator cycle of labels
    edges = [(0, i + 1, .5) for i in range(4)]
    edges += [(cyc[i] + 1, cyc[(i + 1) % 4] + 1, .5) for i in range(4)]
    edges += [(5, i + 1, .5) for i in range(4)]
    return 6, edges

PIECES = {}
def add(name, ne, root):
    n, edges = ne
    T, ts = tours(n, edges, root)
    PIECES[name] = (n, edges, root, T)
    print(f"piece {name:22s} n={n} root={root} tight sets(>=2)={len(ts)} hierarchical tours={len(T)}", flush=True)

G = [(0, 1), (0, 2), (0, 3)]   # the three groupings {12|34}, {13|24}, {14|23} (0-based: partner of label 0)
for g in G:
    add(f"in:tri{g}", triangle(g), 0)
add("in:K5", k5(), 0)
for g in G:
    add(f"in:oct{g}", octa(g), 0)
add("out:tri(12->root)", triangle((0, 1)), 1)
add("out:K5(1->root)", k5(), 1)
add("out:oct(antipode)", octa((0, 2)), 5)
add("out:oct(1->root)", octa((0, 2)), 1)

states = [m for m in itertools.product(range(3), repeat=4) if sum(m) % 2 == 0 and sum(m) > 0]
sidx = {m: i for i, m in enumerate(states)}

def solve(names, rho_fixed=None, extra=None):
    """min rho s.t. common nu.  variables: rho, nu[states], then laws."""
    nS = len(states)
    cols = 1 + nS + sum(len(PIECES[k][3]) for k in names)
    Aeq, beq, Aub, bub = [], [], [], []
    row = np.zeros(cols); row[1:1 + nS] = 1; Aeq.append(csr_matrix(row)); beq.append(1.0)
    off = 1 + nS
    for k in names:
        n, edges, root, T = PIECES[k]
        nt = len(T)
        bstate = np.array([sidx[tuple(int(v) for v in t[:4])] for t in T])
        M = lil_matrix((nS, cols))
        for j, b in enumerate(bstate): M[b, off + j] = 1
        for i in range(nS): M[i, 1 + i] = -1
        Aeq.append(M.tocsr()); beq += [0.0] * nS
        U = lil_matrix((len(edges), cols))
        for e, (u, v, x) in enumerate(edges):
            U[e, off:off + nt] = T[:, e]
            U[e, 0] = -x
        Aub.append(U.tocsr()); bub += [0.0] * len(edges)
        off += nt
    c = np.zeros(cols); c[0] = 1
    bounds = [(0, None)] * cols
    if rho_fixed is not None: bounds[0] = (rho_fixed, rho_fixed)
    if extra is not None:
        c = np.zeros(cols)
        for m, w in extra.items(): c[1 + sidx[m]] = w
    r = linprog(c, A_ub=vstack(Aub), b_ub=bub, A_eq=vstack(Aeq), b_eq=beq, bounds=bounds, method="highs")
    if r.status != 0: return None, None
    nu = {states[i]: r.x[1 + i] for i in range(nS) if r.x[1 + i] > 1e-9}
    return (r.x[0] if extra is None else r.fun), nu

inners = [k for k in PIECES if k.startswith("in:")]
outers = [k for k in PIECES if k.startswith("out:")]
print("\npairwise glued values  rho(outer, inner)  [= rho_H of the glued point, by the Gluing Lemma]")
for o in outers:
    vals = []
    for i in inners:
        v, _ = solve([o, i]); vals.append(v)
    print(f"  {o:20s} " + "  ".join(f"{i[3:]}:{v:.4f}" for i, v in zip(inners, vals)), flush=True)
print("\none boundary law nu for ALL inner pieces at once (inside untyped), per outer piece: min rho")
for o in outers:
    v, nu = solve([o] + inners)
    print(f"  {o:20s} rho = {v:.6f}   nu = " + ", ".join(f"{''.join(map(str,m))}:{p:.4f}" for m, p in sorted(nu.items(), key=lambda t: -t[1])), flush=True)
print("\none nu for all inner pieces AND all outer pieces (fully untyped, fixed labels):")
v, nu = solve(outers + inners)
print("  rho =", None if v is None else round(v, 6), "" if nu is None else ", ".join(f"{''.join(map(str,m))}:{p:.4f}" for m, p in sorted(nu.items(), key=lambda t: -t[1])))
print("\ninner pieces only (acceptance regions intersect?) min rho:", round(solve(inners)[0], 6))
# room at rho = 1.45, 1.49: range of the 4-crossing mass (all states with sum>=4) of a common nu, outer triangle
four = {m: 1.0 for m in states if sum(m) >= 4}
for rho in (4 / 3, 1.4, 1.45, 1.49):
    for o in outers:
        lo, _ = solve([o] + inners, rho_fixed=rho, extra=four)
        hi, _ = solve([o] + inners, rho_fixed=rho, extra={m: -1.0 for m in four})
        print(f"  rho={rho:.4f} {o:20s} mass of boundary states with >=4 crossings in a common nu: "
              + ("infeasible" if lo is None else f"[{lo:.4f}, {-hi:.4f}]"), flush=True)

# typing by the direction of the root: outer triangles with every choice of the pair of labels that leads to the root
print("\nouter triangle, all 6 choices of the root pair, one nu for all of them and all inner pieces:")
def triangle_root(pair):
    g = sorted(pair); o = sorted(set(range(4)) - set(g))
    to = {g[0]: 1, g[1]: 1, o[0]: 2, o[1]: 2}
    return 3, [(0, to[i], .5) for i in range(4)] + [(1, 2, 1.0)]
allout = []
for pair in itertools.combinations(range(4), 2):
    nm = f"out:tri{pair}->root"; add(nm, triangle_root(pair), 1); allout.append(nm)
v, nu = solve(allout + inners)
print("  all six root pairs: rho =", None if v is None else round(v, 6))
v, nu = solve(allout[:1] + allout[-1:] + inners)
print("  root pair {12} or {34} (the outer bipartition known, the root side unknown): rho =", None if v is None else round(v, 6),
      "" if nu is None else ", ".join(f"{''.join(map(str,m))}:{p:.4f}" for m, p in sorted(nu.items(), key=lambda t: -t[1])))
v, nu = solve(allout[:1] + allout[-1:] + ["in:tri(0, 2)", "in:tri(0, 3)", "in:K5", "in:oct(0, 1)", "in:oct(0, 2)", "in:oct(0, 3)"])
print("  same, inner triangles only transversal: rho =", None if v is None else round(v, 6))
