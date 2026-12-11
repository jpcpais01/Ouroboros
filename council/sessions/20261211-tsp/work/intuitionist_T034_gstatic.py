"""INTUITIONIST T034: the STATIC form of Lemma G.  One tree law on V-u (marginals tau), ONE vector y >= 0 on E(V-u):
     tau + y <= rho * x|_{V-u},      y(delta S) >= r(S) := 1 - min(w(u,S), w(u,V-u-S))  for ALL S subset V-u,   w = (3/2)(x-d) on delta(u).
   GS = min rho.  GS <= 3/2 proves R(3/2) at (x,u,d) by Lemma G (demands are asked at all cuts, not only T-odd ones).
   Also WOL = same with y = z0/2 fixed (Wolsey; = 3/2 iff spread) for comparison.  Float HiGHS."""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
from visionary_T015_bridge_lp import extreme_d
from intuitionist_T020_g2_schemes import span_trees

def gstatic(n, edges, x, u, dfull):
    m = len(edges); w = 1.5 * (x - dfull)
    inner = [i for i in range(m) if u not in edges[i]]; du = [i for i in range(m) if u in edges[i]]
    Vu = [v for v in range(n) if v != u]; pos = {v: k for k, v in enumerate(Vu)}
    trees = span_trees(n, edges, (Vu, inner)); NT = len(trees); ni = len(inner)
    N = NT + ni + 1; A = []; b = []
    for a, i in enumerate(inner):
        r = np.zeros(N); r[[j for j, t in enumerate(trees) if i in t]] = 1; r[NT + a] = 1; r[-1] = -x[i]; A.append(r); b.append(0)
    worst = 0.0
    for mask in range(1, 2 ** len(Vu) - 1):
        inS = lambda v: (mask >> pos[v]) & 1
        wS = sum(w[i] for i in du if inS(edges[i][0] if edges[i][1] == u else edges[i][1]))
        dem = 1 - min(wS, 2 - wS)
        if dem <= 1e-12: continue
        r = np.zeros(N); cutz = 0.0
        for a, i in enumerate(inner):
            if inS(edges[i][0]) != inS(edges[i][1]): r[NT + a] = -1; cutz += x[i]
        A.append(r); b.append(-dem); worst = max(worst, dem - cutz / 2)
    c = np.zeros(N); c[-1] = 1
    Aeq = np.zeros((1, N)); Aeq[0, :NT] = 1
    res = linprog(c, A_ub=np.array(A), b_ub=b, A_eq=Aeq, b_eq=[1], bounds=[(0, None)] * N, method="highs")
    return (res.fun if res.status == 0 else float("inf")), worst

def run(name, n, edges, x, roots=None):
    x = np.array([float(t) for t in x]); m = len(edges); out = []
    for u in (roots if roots is not None else range(n)):
        du = [i for i, e in enumerate(edges) if u in e]
        for d in extreme_d([x[i] for i in du], mass=2/3):
            if all(di <= 2/3 * x[i] + 1e-9 for di, i in zip(d, du)): continue
            dfull = np.zeros(m)
            for i, di in zip(du, d): dfull[i] = di
            GS, worst = gstatic(n, edges, x, u, dfull)
            print(f"{name} u={u} d={[round(float(t),4) for t in d]} x_u={[round(float(x[i]),4) for i in du]} | GS={GS:.6f}  (Wolsey deficit {worst:.4f})", flush=True)
            out.append(GS)
    return out

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "small"; res = []
    if which == "small":
        e = list(itertools.combinations(range(4), 2)); res += run("K4 at 2/3", 4, e, [2/3] * 6, roots=[0])
        res += run("K4 (3/4,3/4,1/2)", 4, e, [.75, .75, .5, .5, .75, .75], roots=[0])
        e = list(itertools.combinations(range(5), 2)); res += run("K5 half", 5, e, [.5] * 10, roots=[0])
        e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]; res += run("prism", 6, e, [.5]*6+[1]*3, roots=[0])
        e = [(i, 3 + j) for i in range(3) for j in range(3)]; res += run("K33 at 2/3", 6, e, [2/3] * 9, roots=[0])
        n = 9; e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5)]; x = [.5]*6
        for i in range(3):
            e += [(i, 6 + i), (6 + i, 3 + i)]; x += [1, 1]
        res += run("E_1", n, e, x, roots=[0, 6])
    elif which == "chp":
        from craftsman_T016_rroot import read_chp
        path, n = sys.argv[2], int(sys.argv[3]); cnt = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
        for k, (edges, x) in enumerate(read_chp(path, n)[:cnt]):
            res += run(f"CHP n={n} #{k}", n, edges, x)
    R = np.array(res)
    vals, cnts = np.unique(np.round(R, 5), return_counts=True)
    print(f"# data={len(R)}  GS<=3/2 in {(R <= 1.5 + 1e-7).sum()}  values: {dict(zip(vals.tolist(), cnts.tolist()))}")
