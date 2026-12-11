"""VISIONARY T015: graded rooted conjecture R(rho): for d<=x on one star delta(u) with d(delta(u)) = mu = 2-2/rho,
rho (x-d) dominates a convex combination of tours.  For each instance and each mu print
   worst over (u, extreme d) of min{rho' : E[1_F] <= rho'(x-d)}   versus the trivial lower bound 2/(2-mu)."""
import itertools, sys
import numpy as np
from visionary_T015_bridge_lp import tours, cut_rows, solve, extreme_d, cv_point, cubic_ham

def rootval(n, edges, x, F, mu):
    x = np.array(x, float); I = np.eye(len(edges)); worst = 0; at = None
    for u in range(n):
        idx = [i for i, e in enumerate(edges) if u in e]
        for d in extreme_d([x[i] for i in idx], mass=mu):
            xd = x.copy()
            for i, di in zip(idx, d): xd[i] -= di
            r = solve(F, I, xd)
            if r > worst: worst, at = r, (u, tuple(float(t) for t in d))
    return worst, at

def run(name, n, edges, x):
    if (cut_rows(n, edges) @ np.array(x, float)).min() < 2 - 1e-9:
        print(name, "| not a subtour point, skipped"); return
    F = tours(n, edges); out = []
    for mu in (0.25, 0.4, 0.5, 2 - 2 / 1.49, 2 / 3, 0.8, 1.0):
        w, at = rootval(n, edges, x, F, mu)
        out.append(f"mu={mu:.4f}: {w:.5f} (lb {2/(2-mu):.5f}){'' if abs(w-2/(2-mu))<1e-6 else ' *'}")
    print(name, "|", "; ".join(out), flush=True)

if __name__ == "__main__":
    e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]; run("prism half", 6, e, [.5]*6+[1]*3)
    n = 9; e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5)]; x = [.5]*6
    for i in range(3):
        e += [(i, 6 + i), (6 + i, 3 + i)]; x += [1, 1]
    run("envelope E_1", n, e, x)
    e = list(itertools.combinations(range(5), 2)); run("K5 half", 5, e, [.5]*10)
    e = [(i, 3 + j) for i in range(3) for j in range(3)]; run("K33 2/3", 6, e, [2/3]*9)
    for pm in ([(0, 3), (1, 5), (2, 6), (4, 7)], [(0, 4), (1, 5), (2, 6), (3, 7)]):
        for a in (0.5, 2/3, 0.75):
            edges, x = cv_point(8, pm, a); run(f"CV8 {pm} a={a:.3f}", 8, edges, x)
    from visionary_T015_nonhalf_vertices import vertices
    for supp in vertices(9, 1500, 1):
        run("third-integral vertex n=9 (m=%d)" % len(supp), 9, [e for e, f in supp], [float(f) for e, f in supp])
