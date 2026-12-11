"""CRAFTSMAN T005: test of Conjecture D ('half-use of evenness') on small instances.
For T ~ max entropy and theta in [0,1]:  D_theta(x) = max_{w>=0 on tight sets, sum w = 1}  sum_S w_S ( E|J_w cap dS| - 1 + theta*P[S even] ),
J_w = min-cost T-join for c = sum w_S delta(S).  By minimax, D_theta <= 0  iff  there is a (randomized) choice of joins with
E|J cap dS| <= 1 - theta*P[S even] for ALL tight S simultaneously.  Reports D_theta and theta* = largest theta with D_theta <= 0 (bisection).
"""
import sys, numpy as np
from scipy.optimize import linprog
import craftsman_T005_ratio_machine as M

def Dtheta(I, peven, theta, tol=1e-7, maxit=300):
    k = len(I.tight); w = np.full(k, 1.0/k); cuts = []; best = -9
    shift = 1 - theta*peven
    for it in range(maxit):
        c = w @ I.A; D, nxt = I.sp(c); vec = np.zeros(I.m)
        for O, pr in I.byO.items():
            cost, jv = I.minjoin(D, nxt, O); vec += pr*jv
        g = I.A @ vec - shift
        best = max(best, g @ w); cuts.append(g)
        cobj = np.zeros(k+1); cobj[-1] = -1
        Aub = np.hstack([-np.array(cuts), np.ones((len(cuts), 1))])
        r = linprog(cobj, A_ub=Aub, b_ub=np.zeros(len(cuts)), A_eq=np.hstack([np.ones((1, k)), np.zeros((1, 1))]), b_eq=[1],
                    bounds=[(0, None)]*k+[(None, None)], method='highs')
        ub = -r.fun; w = r.x[:k]
        if ub - best < tol: break
    return ub

for nm in sys.argv[1:]:
    I = {"K5": M.K5, "octa": M.octa, "K44": M.K44, "C7": lambda: M.circ(7), "C8": lambda: M.circ(8), "env2": lambda: M.envelope(2),
         "env3": lambda: M.envelope(3), "env4": lambda: M.envelope(4), "env5": lambda: M.envelope(5), "ring4": lambda: M.ring(4), "ring5": lambda: M.ring(5)}[nm]()
    peven = []
    for S in I.tight:
        cr = I.M @ np.array([1.0 if ((u in S) != (v in S)) else 0.0 for (u, v) in I.edges])
        peven.append(float(I.p @ (cr % 2 == 0)))
    peven = np.array(peven)
    d0, dh, d1 = (Dtheta(I, peven, t) for t in (0.0, 0.5, 1.0))
    lo, hi = 0.0, 1.0
    if d1 <= 1e-6: lo = 1.0
    else:
        for _ in range(12):
            mid = (lo+hi)/2
            if Dtheta(I, peven, mid) <= 1e-6: lo = mid
            else: hi = mid
    print(f"{I.name:28s} n={I.n:2d}  Peven in [{peven.min():.4f},{peven.max():.4f}]  D_0={d0:+.5f}  D_1/2={dh:+.5f}  D_1={d1:+.5f}  theta*~{lo:.3f}", flush=True)
