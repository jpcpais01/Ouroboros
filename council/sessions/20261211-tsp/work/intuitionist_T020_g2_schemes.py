"""INTUITIONIST T020: gap G2 = R(3/2) at extreme d.  Which tree law / join vector can prove it?
For an instance (x, u, d) with d(delta(u)) = 2/3 compute (float HiGHS LPs):
  R      = min rho : rho (x-d) dominates a law on tours inside supp(x-d)            (exact enumeration, mult <= 2)
  STATIC = min rho : tree law (any spanning trees of supp(x-d)) + ONE join vector y with y(delta S) >= 1 for ALL S
                     (Wolsey's scheme with the best possible tree marginals and the best tree-independent join)
  Z0     = R with the extra demand that every tour F carries a spanning tree T of F-u and E[chi^T] = x restricted to V-u
  EVEN   = R restricted to tours with degree exactly 2 at every neighbour v of u whose edge uv is removed entirely
"""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
from visionary_T015_bridge_lp import tours, cut_rows, extreme_d

def span_trees(n, edges, allowed):
    """all spanning trees (as index tuples) of the graph on vertex list `allowed` verts using edge indices in edges dict"""
    verts, eidx = allowed
    k = len(verts); out = []
    for comb in itertools.combinations(eidx, k - 1):
        par = {v: v for v in verts}
        def find(a):
            while par[a] != a:
                par[a] = par[par[a]]; a = par[a]
            return a
        ok = True
        for i in comb:
            a, b = find(edges[i][0]), find(edges[i][1])
            if a == b: ok = False; break
            par[a] = b
        if ok: out.append(comb)
    return out

def lp_min_rho(cols, w, extra_eq=None):
    """min rho : sum lam_j cols[j] <= rho w, sum lam = 1 (+ optional equalities A lam = b)."""
    cols = np.array(cols, float); N, m = cols.shape
    A = np.hstack([cols.T, -np.array(w)[:, None]]); c = np.zeros(N + 1); c[-1] = 1
    Aeq = [np.r_[np.ones(N), 0]]; beq = [1.0]
    if extra_eq is not None:
        M, b = extra_eq
        for r, bb in zip(M, b): Aeq.append(np.r_[r, 0]); beq.append(bb)
    r = linprog(c, A_ub=A, b_ub=np.zeros(m), A_eq=np.array(Aeq), b_eq=beq, bounds=[(0, None)] * (N + 1), method="highs")
    return (r.fun, r.x) if r.status == 0 else (float("inf"), None)

def study(name, n, edges, x, u, d_full, F_all, verbose=False):
    x = np.array(x, float); m = len(edges); z = x - d_full
    supp = [i for i in range(m) if z[i] > 1e-9]
    Fz = F_all[np.all(F_all[:, [i for i in range(m) if i not in supp]] == 0, axis=1)] if len(supp) < m else F_all
    du = [i for i in range(m) if u in edges[i]]
    Fz = Fz[Fz[:, du].sum(axis=1) == 2]          # root degree exactly 2 is forced anyway
    R, lam = lp_min_rho(Fz, z)
    # STATIC
    trees = span_trees(n, edges, (list(range(n)), supp))
    cuts = cut_rows(n, edges)
    NT = len(trees); 
    # variables: lam_T (NT), y (m), rho
    c = np.zeros(NT + m + 1); c[-1] = 1
    A = []; b = []
    TM = np.zeros((m, NT))
    for j, t in enumerate(trees): TM[list(t), j] = 1
    A1 = np.hstack([TM, np.eye(m), -z[:, None]]); A.append(A1); b += [0] * m
    A2 = np.hstack([np.zeros((len(cuts), NT)), -cuts, np.zeros((len(cuts), 1))]); A.append(A2); b += [-1] * len(cuts)
    Aeq = [np.r_[np.ones(NT), np.zeros(m + 1)]]; beq = [1]
    for i in range(m):
        if i not in supp:
            r = np.zeros(NT + m + 1); r[NT + i] = 1; Aeq.append(r); beq.append(0)
    r = linprog(c, A_ub=np.vstack(A), b_ub=b, A_eq=np.array(Aeq), b_eq=beq, bounds=[(0, None)] * (NT + m + 1), method="highs")
    STATIC = r.fun if r.status == 0 else float("inf")
    # Z0: tours with an embedded tree of V-u, tree marginals x on E(V-u)
    Vu = [v for v in range(n) if v != u]; inner = [i for i in range(m) if u not in edges[i]]
    cols = []; treecols = []
    for F in Fz:
        sF = [i for i in inner if F[i] > 0]
        for t in span_trees(n, edges, (Vu, sF)):
            cols.append(F); tc = np.zeros(m); tc[list(t)] = 1; treecols.append(tc)
    treecols = np.array(treecols)
    Z0, _ = lp_min_rho(cols, z, extra_eq=(treecols[:, inner].T, x[inner]))
    # EVEN at fully removed neighbours
    rem = [i for i in du if z[i] < 1e-9]
    Fe = Fz
    for i in rem:
        v = edges[i][0] if edges[i][1] == u else edges[i][1]
        dv = [j for j in range(m) if v in edges[j]]
        Fe = Fe[Fe[:, dv].sum(axis=1) == 2]
    EVEN, _ = lp_min_rho(Fe, z) if len(Fe) else (float("inf"), None)
    print(f"{name} u={u} d={[round(float(d_full[i]),4) for i in du]} x_u={[float(x[i]) for i in du]} | R={R:.5f} STATIC={STATIC:.5f} Z0={Z0:.5f} EVEN={EVEN:.5f} | tours={len(Fz)} trees={NT}", flush=True)
    return R, STATIC, Z0, EVEN

def run(name, n, edges, x, roots=None, mu=2/3):
    F_all = tours(n, edges); x = np.array(x, float)
    res = []
    for u in (roots if roots is not None else range(n)):
        du = [i for i, e in enumerate(edges) if u in e]
        for d in extreme_d([x[i] for i in du], mass=mu):
            if all(di <= 2/3 * x[i] + 1e-9 for di, i in zip(d, du)): continue      # spread: proven
            dfull = np.zeros(len(edges))
            for i, di in zip(du, d): dfull[i] = di
            res.append(study(name, n, edges, x, u, dfull, F_all))
    return res

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "small"
    if which in ("small", "all"):
        e = list(itertools.combinations(range(4), 2)); run("K4 at 2/3", 4, e, [2/3] * 6, roots=[0])
        e = list(itertools.combinations(range(5), 2)); run("K5 half", 5, e, [.5] * 10, roots=[0])
        e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]; run("prism", 6, e, [.5]*6+[1]*3, roots=[0])
        e = [(i, 3 + j) for i in range(3) for j in range(3)]; run("K33 at 2/3", 6, e, [2/3] * 9, roots=[0])
    if which in ("E1", "all"):
        n = 9; e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5)]; x = [.5]*6
        for i in range(3):
            e += [(i, 6 + i), (6 + i, 3 + i)]; x += [1, 1]
        run("E_1", n, e, x, roots=[0, 6])
