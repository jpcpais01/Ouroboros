"""INTUITIONIST T020: does EVERY tree law on V-u with marginals z0 = x|_{V-u} admit a completion to R(3/2) at extreme d,
or must the tree law be chosen?  For random vertices lam of {lam >= 0 : sum lam_T chi^T = z0} solve
   min rho : mu_{T,F} >= 0 (T subset F-u), sum_F mu_{T,F} = lam_T, sum mu F <= rho (x-d).      (float HiGHS)"""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
from visionary_T015_bridge_lp import tours, extreme_d
from intuitionist_T020_g2_schemes import span_trees

def run(name, n, edges, x, u, seeds=8):
    x = np.array(x, float); m = len(edges); F_all = tours(n, edges)
    du = [i for i in range(m) if u in edges[i]]; inner = [i for i in range(m) if u not in edges[i]]
    Vu = [v for v in range(n) if v != u]
    trees = span_trees(n, edges, (Vu, inner)); NT = len(trees)
    TM = np.zeros((len(inner), NT))
    for j, t in enumerate(trees): TM[[inner.index(i) for i in t], j] = 1
    rng = np.random.default_rng(1)
    for d in extreme_d([x[i] for i in du], mass=2/3):
        if all(di <= 2/3 * x[i] + 1e-9 for di, i in zip(d, du)): continue
        dfull = np.zeros(m)
        for i, di in zip(du, d): dfull[i] = di
        z = x - dfull; rows = [i for i in range(m) if z[i] > 1e-9]
        Fz = F_all[np.all(F_all[:, [i for i in range(m) if i not in rows]] == 0, axis=1)]
        Fz = Fz[Fz[:, du].sum(axis=1) == 2]
        pairs = [(j, k) for j, t in enumerate(trees) for k, F in enumerate(Fz) if all(F[i] > 0 for i in t)]
        vals = []
        for s in range(seeds):
            obj = rng.normal(size=NT)
            r0 = linprog(obj, A_eq=np.vstack([TM, np.ones(NT)]), b_eq=np.r_[x[inner], 1], bounds=[(0, None)] * NT, method="highs")
            lam = r0.x; N = len(pairs)
            A = np.zeros((len(rows), N + 1)); Aeq = np.zeros((NT, N + 1))
            for c, (j, k) in enumerate(pairs):
                A[:, c] = Fz[k][rows]; Aeq[j, c] = 1
            A[:, -1] = -z[rows]; cc = np.zeros(N + 1); cc[-1] = 1
            r = linprog(cc, A_ub=A, b_ub=np.zeros(len(rows)), A_eq=Aeq, b_eq=lam, bounds=[(0, None)] * (N + 1), method="highs")
            vals.append((round(r.fun, 5) if r.status == 0 else float("inf"), int((lam > 1e-9).sum())))
        print(f"{name} u={u} d={[round(float(t),4) for t in d]} trees(V-u)={NT} | (value, support of tree law) per random vertex law: {vals}", flush=True)

if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "small"
    if w == "small":
        e = list(itertools.combinations(range(5), 2)); run("K5 half", 5, e, [.5] * 10, 0, seeds=6)
        e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]; run("prism", 6, e, [.5]*6+[1]*3, 0)
    else:
        n = 9; e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5)]; x = [.5]*6
        for i in range(3):
            e += [(i, 6 + i), (6 + i, 3 + i)]; x += [1, 1]
        run("E_1", n, e, x, 0)
