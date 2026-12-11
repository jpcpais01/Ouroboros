"""VISIONARY T020 (second script).  HT(rho): hierarchical tours w.r.t. a root r (F[S] connected for EVERY x-tight S not
containing r, including S=V-r), doubling allowed.   ht(x,r) = min rho : rho x dominates a mixture of hierarchical tours.
HT-R: same with the rooted refund: min t : t (x-d) dominates hierarchical tours, d extreme of mass mu at r (target 2/(2-mu)).
Float LPs, full enumeration (multiplicities 0,1,2)."""
import itertools, sys
import numpy as np
from visionary_T015_bridge_lp import tours, cut_rows, solve, extreme_d, cubic_ham, cv_point
from visionary_T020_selfrep import envelope, conn_inside, tight_sets

def run(name, n, edges, x, masses=(0.5, 2/3)):
    x = np.array(x, float); m = len(edges); F = tours(n, edges); I = np.eye(m)
    base = solve(F, I, x); out = []
    for r in range(n):
        TS = tight_sets(n, edges, x, r) + [[v for v in range(n) if v != r]]
        keep = np.array([all(conn_inside(f, edges, S) for S in TS) for f in F]); F1 = F[keep]
        ht = solve(F1, I, x)
        idx = [i for i, e in enumerate(edges) if r in e]; rr = []
        for mu in masses:
            w = 0.0
            for d in extreme_d([x[i] for i in idx], mu):
                xd = x.copy()
                for i, di in zip(idx, d): xd[i] -= di
                w = max(w, solve(F1, I, xd))
            rr.append(w)
        out.append((ht, rr))
    hts = [o[0] for o in out]
    print(f"{name}: n={n} rho_CV={base:.5f} | HT over roots: min={min(hts):.5f} max={max(hts):.5f} | "
          + " ".join(f"HT-R(mu={mu:.3f}; target {2/(2-mu):.5f}): max over roots,d = {max(o[1][k] for o in out):.5f}" for k, mu in enumerate(masses)), flush=True)

if __name__ == "__main__":
    for a in [(0,0,0), (0,0,1), (0,1,1), (1,1,1), (0,0,2), (2,1,1), (2,2,1), (2,2,2)]:
        n, e, x, _ = envelope(a); run(f"E{a}", n, e, x)
    e5 = list(itertools.combinations(range(5), 2)); run("K5/2", 5, e5, [0.5]*10)
    for gi, pm in enumerate(cubic_ham(8)):
        e, x = cv_point(8, pm, 0.5)
        C = cut_rows(8, e)
        if (C @ np.array(x)).min() < 2 - 1e-9: continue
        run(f"CV8 #{gi} {pm}", 8, e, x)
        e, x = cv_point(8, pm, 1/3)
        if (C @ np.array(x)).min() < 2 - 1e-9: continue
        run(f"CV8 #{gi} a=1/3", 8, e, x)
