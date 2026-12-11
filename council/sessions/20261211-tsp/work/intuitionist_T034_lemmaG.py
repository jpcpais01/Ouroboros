"""INTUITIONIST T034: Lemma G (rooted two-parity lemma) as an LP, against the tour LP.
For (x, u, d), d on delta(u), mass 2/3, w = x - d:
  R     = min rho : rho w dominates a law on tours inside supp(w)                 (exact enumeration, mult <= 2)
  G     = min rho : law lam on spanning trees T of V-u, vectors Y_T >= 0 on E(V-u), W_T >= 0 on delta(u) (scaled by lam_T),
                    W_T(delta u) = 2 lam_T,
                    Y_T(delta S) + W_T(E(u,S)) >= lam_T   for every S subset V-u with |delta_T(S)| ODD   (T-even cuts: nothing)
                    sum_T (lam_T chi^T + Y_T) <= rho w on E(V-u),  sum_T W_T <= rho w on delta(u)
  Gfix  = G with W_T = lam_T * (3/2) w on delta(u)  (endpoint marginals not allowed to depend on the tree)
  EVEN  = R restricted to tours with degree exactly 2 at the far end of every edge of delta(u) that d removes entirely
Lemma G says R = G whenever rho w(delta u) = 2 at the optimum (root degree 2 forced).  Float HiGHS, no certificates.
"""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
from visionary_T015_bridge_lp import tours, extreme_d
from intuitionist_T020_g2_schemes import span_trees, lp_min_rho

def gform(n, edges, x, u, dfull, fix_w=False):
    m = len(edges); w = x - dfull
    inner = [i for i in range(m) if u not in edges[i]]
    du = [i for i in range(m) if u in edges[i] and w[i] > 1e-9]
    Vu = [v for v in range(n) if v != u]; pos = {v: k for k, v in enumerate(Vu)}
    trees = span_trees(n, edges, (Vu, inner)); NT = len(trees)
    ni, nu = len(inner), len(du); blk = 1 + ni + nu           # per tree: lam, Y (ni), W (nu)
    N = NT * blk + 1
    rows = []; rhs = []                                       # A_ub x <= b
    A = lil_matrix((ni + nu + NT * (2 ** len(Vu)), N)); r = 0
    for a, i in enumerate(inner):
        for j, t in enumerate(trees):
            if i in t: A[r, j * blk] = 1
            A[r, j * blk + 1 + a] = 1
        A[r, N - 1] = -w[i]; r += 1
    for b, i in enumerate(du):
        for j in range(NT): A[r, j * blk + 1 + ni + b] = 1
        A[r, N - 1] = -w[i]; r += 1
    for j, t in enumerate(trees):
        for mask in range(1, 2 ** len(Vu) - 1):
            inS = lambda v: (mask >> pos[v]) & 1
            if sum(1 for i in t if inS(edges[i][0]) != inS(edges[i][1])) % 2 == 0: continue
            A[r, j * blk] = 1
            for a, i in enumerate(inner):
                if inS(edges[i][0]) != inS(edges[i][1]): A[r, j * blk + 1 + a] = -1
            for b, i in enumerate(du):
                v = edges[i][0] if edges[i][1] == u else edges[i][1]
                if inS(v): A[r, j * blk + 1 + ni + b] = -1
            r += 1
    A = A[:r].tocsr()
    Aeq = lil_matrix((1 + NT + (NT * nu if fix_w else 0), N)); beq = []
    for j in range(NT): Aeq[0, j * blk] = 1
    beq.append(1.0); q = 1
    for j in range(NT):
        Aeq[q, j * blk] = -2
        for b in range(nu): Aeq[q, j * blk + 1 + ni + b] = 1
        beq.append(0.0); q += 1
    if fix_w:
        for j in range(NT):
            for b, i in enumerate(du):
                Aeq[q, j * blk + 1 + ni + b] = 1; Aeq[q, j * blk] = -1.5 * w[i]; beq.append(0.0); q += 1
    c = np.zeros(N); c[-1] = 1
    res = linprog(c, A_ub=A, b_ub=np.zeros(r), A_eq=Aeq.tocsr(), b_eq=beq, bounds=[(0, None)] * N, method="highs")
    return (res.fun if res.status == 0 else float("inf")), NT

def run(name, n, edges, x, roots=None, F_all=None, only_nonspread=True, mass=2/3):
    x = np.array([float(t) for t in x]); m = len(edges)
    if F_all is None: F_all = tours(n, edges)
    out = []
    for u in (roots if roots is not None else range(n)):
        du = [i for i, e in enumerate(edges) if u in e]
        for d in extreme_d([x[i] for i in du], mass=mass):
            spread = all(di <= 2/3 * x[i] + 1e-9 for di, i in zip(d, du))
            if spread and only_nonspread: continue
            dfull = np.zeros(m)
            for i, di in zip(du, d): dfull[i] = di
            w = x - dfull; supp = [i for i in range(m) if w[i] > 1e-9]
            Fz = F_all[np.all(F_all[:, [i for i in range(m) if i not in supp]] == 0, axis=1)]
            Fz = Fz[Fz[:, du].sum(axis=1) == 2]
            R, _ = lp_min_rho(Fz, w)
            Fe = Fz
            for i in du:
                if w[i] < 1e-9:
                    v = edges[i][0] if edges[i][1] == u else edges[i][1]
                    Fe = Fe[Fe[:, [j for j in range(m) if v in edges[j]]].sum(axis=1) == 2]
            EVEN = lp_min_rho(Fe, w)[0] if len(Fe) else float("inf")
            G, NT = gform(n, edges, x, u, dfull)
            Gfix, _ = gform(n, edges, x, u, dfull, fix_w=True)
            print(f"{name} u={u} d={[round(float(t),4) for t in d]} x_u={[round(float(x[i]),4) for i in du]}"
                  f" | R={R:.6f} G={G:.6f} Gfix={Gfix:.6f} EVEN={EVEN:.6f} | trees(V-u)={NT} tours={len(Fz)}", flush=True)
            out.append((R, G, Gfix, EVEN))
    return out

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "small"
    res = []
    if which == "small":
        e = list(itertools.combinations(range(4), 2)); res += run("K4 at 2/3", 4, e, [2/3] * 6, roots=[0])
        # K4 with matching weights 3/4, 3/4, 1/2: an edge with 2/3 < x_f < 1
        res += run("K4 (3/4,3/4,1/2)", 4, e, [.75, .75, .5, .5, .75, .75], roots=[0])
        e = list(itertools.combinations(range(5), 2)); res += run("K5 half", 5, e, [.5] * 10, roots=[0])
        e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]; res += run("prism", 6, e, [.5]*6+[1]*3, roots=[0])
        e = [(i, 3 + j) for i in range(3) for j in range(3)]; res += run("K33 at 2/3", 6, e, [2/3] * 9, roots=[0])
    elif which == "E1":
        n = 9; e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5)]; x = [.5]*6
        for i in range(3):
            e += [(i, 6 + i), (6 + i, 3 + i)]; x += [1, 1]
        res += run("E_1", n, e, x, roots=[0, 6])
    elif which == "mass":        # Lemma G away from the trivial bound: root degree 2 imposed on both sides, mass 0.3 and 0.45
        for mu in (0.3, 0.45):
            e = list(itertools.combinations(range(5), 2)); res += run(f"K5 half mu={mu}", 5, e, [.5] * 10, roots=[0], only_nonspread=False, mass=mu)
            e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]; res += run(f"prism mu={mu}", 6, e, [.5]*6+[1]*3, roots=[0, 3], only_nonspread=False, mass=mu)
    elif which == "chp":
        from craftsman_T016_rroot import read_chp
        path, n = sys.argv[2], int(sys.argv[3]); cnt = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
        for k, (edges, x) in enumerate(read_chp(path, n)[:cnt]):
            res += run(f"CHP n={n} #{k}", n, edges, x)
    R = np.array(res)
    if len(R):
        print(f"# data={len(R)}  max|R-G|={np.max(np.abs(R[:,0]-R[:,1])):.2e}  max R={R[:,0].max():.6f}  max EVEN={R[:,3].max():.6f}"
              f"  #(Gfix > R + 1e-6)={(R[:,2] > R[:,0] + 1e-6).sum()}  max Gfix={R[:,2].max():.6f}")
