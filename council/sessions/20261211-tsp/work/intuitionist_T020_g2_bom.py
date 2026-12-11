"""INTUITIONIST T020: is G2 provable by a Best-of-Many scheme with an EXPLICIT one-parameter join vector?
Scheme BOM(kappa-grid):  T = spanning tree of V-u (support of x), endpoints (s,t) among usable neighbours of u (s=t: u pendant),
   join vector on E(V-u):   y = (1/2 - k) z0 + k chi^T ,   z0 = x restricted to V-u,   k in a grid,
   admissible iff y(delta S) >= 1 for every S subset V-u that is odd for  odd(T) xor {s} xor {t}.
LP: law on admissible (T,s,t,k) with E[chi^T + y] <= rho * 3/2... we minimise rho with
   E[chi^T + y] <= rho z0 on E(V-u),   E[mult at u] <= rho (x-d) on delta(u).   Target value 3/2.
Variants: 'fix' = tree marginals forced to z0 (then E[y] = z0/2 automatically when k is constant)."""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
from visionary_T015_bridge_lp import extreme_d
from intuitionist_T020_g2_schemes import span_trees

def bom(name, n, edges, x, u, dfull, grid):
    x = np.array(x, float); m = len(edges); z = x - dfull
    Vu = [v for v in range(n) if v != u]; inner = [i for i in range(m) if u not in edges[i]]
    du = [i for i in range(m) if u in edges[i]]
    usable = [i for i in du if z[i] > 1e-9]
    nb = {i: (edges[i][0] if edges[i][1] == u else edges[i][1]) for i in du}
    pos = {v: j for j, v in enumerate(Vu)}
    masks = range(1, 2 ** (len(Vu) - 1))
    cutvec = []
    for mk in masks:
        side = [(mk >> pos[v]) & 1 for v in Vu]
        cutvec.append((np.array([1.0 if side[pos[edges[i][0]]] != side[pos[edges[i][1]]] else 0.0 for i in inner]), side))
    C = np.array([c for c, _ in cutvec]); sides = np.array([s for _, s in cutvec])
    z0 = x[inner]; zc = C @ z0
    trees = span_trees(n, edges, (Vu, inner))
    cols = []; info = []
    for t in trees:
        chi = np.zeros(len(inner)); chi[[inner.index(i) for i in t]] = 1
        tc = C @ chi
        for a in range(len(usable)):
            for b in range(a, len(usable)):
                s, tt = nb[usable[a]], nb[usable[b]]
                sep = (sides[:, pos[s]] != sides[:, pos[tt]])
                odd = ((tc.astype(int) % 2 == 1) ^ sep)          # S is odd for odd(T) xor {s,t}
                for k in grid:
                    yc = (0.5 - k) * zc + k * tc
                    if np.all(yc[odd] >= 1 - 1e-9):
                        col = np.zeros(m)
                        col[inner] = chi + (0.5 - k) * z0 + k * chi
                        col[usable[a]] += 1; col[usable[b]] += 1
                        cols.append(col); info.append((t, s, tt, k))
    if not cols: print(name, "no admissible column"); return None
    cols = np.array(cols); N = len(cols)
    rows = [i for i in range(m) if z[i] > 1e-9]
    A = np.hstack([cols[:, rows].T, -z[rows][:, None]]); c = np.zeros(N + 1); c[-1] = 1
    r = linprog(c, A_ub=A, b_ub=np.zeros(len(rows)), A_eq=[np.r_[np.ones(N), 0]], b_eq=[1], bounds=[(0, None)] * (N + 1), method="highs")
    val = r.fun if r.status == 0 else float("inf")
    used = sorted({info[j][3] for j in range(N) if r.x[j] > 1e-7}) if r.status == 0 else []
    print(f"{name} u={u} d={[round(float(dfull[i]),4) for i in du]} | BOM grid={grid}: {val:.5f}  (kappas used {used}; columns {N}, trees {len(trees)})", flush=True)
    return val

def run(name, n, edges, x, roots, grids):
    x = np.array(x, float)
    for u in roots:
        du = [i for i, e in enumerate(edges) if u in e]
        for d in extreme_d([x[i] for i in du], mass=2/3):
            if all(di <= 2/3 * x[i] + 1e-9 for di, i in zip(d, du)): continue
            dfull = np.zeros(len(edges))
            for i, di in zip(du, d): dfull[i] = di
            for g in grids: bom(name, n, edges, x, u, dfull, g)

if __name__ == "__main__":
    grids = [[0.0], [0.5], [0.0, 0.5], [0.0, 0.125, 0.25, 0.375, 0.5]]
    e = list(itertools.combinations(range(4), 2)); run("K4 at 2/3", 4, e, [2/3] * 6, [0], grids)
    e = list(itertools.combinations(range(5), 2)); x = [.5] * 10
    du = [i for i, ee in enumerate(e) if 0 in ee]; d = np.zeros(10); d[du[0]] = .5; d[du[1]] = 1/6
    for g in grids: bom("K5 half", 5, e, x, 0, d, g)
    e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]; run("prism", 6, e, [.5]*6+[1]*3, [0], grids)
    e = [(i, 3 + j) for i in range(3) for j in range(3)]; run("K33 at 2/3", 6, e, [2/3] * 9, [0], grids[:1] + grids[3:])
    if len(sys.argv) > 1:
        n = 9; e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5)]; x = [.5]*6
        for i in range(3):
            e += [(i, 6 + i), (6 + i, 3 + i)]; x += [1, 1]
        run("E_1", n, e, x, [0, 6], grids[:1] + grids[3:])
