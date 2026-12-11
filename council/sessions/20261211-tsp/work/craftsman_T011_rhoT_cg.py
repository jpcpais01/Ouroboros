"""CRAFTSMAN T011: exact rho_T(x) for half-integral x = G/2 by column generation, DOUBLING ALLOWED.
rho_T(x) = min over laws on connected Eulerian spanning multigraphs F in supp(x) of max over tight S of E|F cap delta(S)|/2.
Master LP: columns = removal tours (inside 2x) + tours found by pricing.  Pricing: for the current rational dual
weights w on tight cuts, c = sum_S w_S delta(S) on support edges, shortest-path closure, exact Held-Karp with tour
reconstruction; the optimal tour is unfolded into support edges (possibly doubled) and added as a column.
Stops when   exact dual bound  OPT(c_w)/(2 sum w)  ==  exact primal bound of the master.   Then rho_T is certified.
Reports whether rho_T(x) < 2 - p*(2x)  (i.e. whether tours inside 2x lose something at x).
Usage: python3 craftsman_T011_rhoT_cg.py  "partner tuple" ...      (CV-class graphs C + 2M)
"""
import sys, ast
from fractions import Fraction as Fr
import numpy as np
from craftsman_T011_core import tight_cuts, valid_R, certify_maxmin
from craftsman_T011_cv_hunt import graph


def hk_tour(n, c):
    N = n - 1; INF = 1 << 60
    c = np.array(c, dtype=np.int64)
    dp = np.full((1 << N, N), INF, dtype=np.int64)
    for j in range(N):
        dp[1 << j, j] = c[n - 1, j]
    cc = c[:N, :N]
    for mask in range(1, 1 << N):
        row = dp[mask]
        best = (row[:, None] + cc).min(axis=0)
        for k in range(N):
            if not (mask >> k) & 1:
                nm = mask | (1 << k)
                if best[k] < dp[nm, k]:
                    dp[nm, k] = best[k]
    full = (1 << N) - 1
    fin = dp[full] + c[:N, n - 1]
    j = int(fin.argmin()); opt = int(fin[j])
    tour = [n - 1, j]; mask = full
    while mask != (1 << j):
        pm = mask ^ (1 << j)
        for i in range(N):
            if (pm >> i) & 1 and dp[pm, i] + cc[i, j] == dp[mask, j]:
                tour.append(i); mask = pm; j = i; break
        else:
            raise RuntimeError("backtrack failed")
    return opt, tour


def rhoT(n, E, verbose=True):
    S, em = tight_cuts(n, E)
    t = len(S)
    R = valid_R(n, E)
    H = np.unique((R[None, :] & em[:, None]) != 0, axis=1).astype(np.int64)     # a = 2 - cross/2 = hit (0/1)
    LB0, UB0, _, _ = certify_maxmin(H)
    assert LB0 == UB0
    pst = LB0
    A = H
    simple = {}
    for k, (u, v) in enumerate(E):
        simple.setdefault((u, v), []).append(k)
    it = 0
    while True:
        LB, UB, muc, wc = certify_maxmin(A)
        wi, sw = wc
        # integer cost on support edges
        INF = 1 << 50
        c = [[INF] * n for _ in range(n)]; nx = [[None] * n for _ in range(n)]
        for i in range(n):
            c[i][i] = 0
        for (u, v), ks in simple.items():
            ce = sum(int(wi[s]) for s in range(t) if (int(em[s]) >> ks[0]) & 1)
            c[u][v] = c[v][u] = ce; nx[u][v] = v; nx[v][u] = u
        for a in range(n):
            for i in range(n):
                for j in range(n):
                    if c[i][a] + c[a][j] < c[i][j]:
                        c[i][j] = c[i][a] + c[a][j]; nx[i][j] = nx[i][a]
        opt, tour = hk_tour(n, c)
        lower = Fr(opt, 2 * sw)                 # exact: rho_T >= lower
        upper = 2 - LB                          # exact: rho_T <= upper (law on explicit tours)
        if verbose:
            print(f"   it {it}: columns={A.shape[1]}  master: rho_T <= {upper}   pricing: rho_T >= {lower}", flush=True)
        if lower == upper:
            return pst, upper, it, A.shape[1] - H.shape[1]
        # unfold the tour into support edges with multiplicities
        mult = {}
        cyc = tour + [tour[0]]
        for a, b in zip(cyc, cyc[1:]):
            while a != b:
                a2 = nx[a][b]
                key = (min(a, a2), max(a, a2)); mult[key] = mult.get(key, 0) + 1
                a = a2
        col = np.zeros(t, dtype=np.int64)
        for s in range(t):
            cross = 0
            for (u, v), mlt in mult.items():
                if (int(em[s]) >> simple[(u, v)][0]) & 1:
                    cross += mlt
            assert cross % 2 == 0 and cross >= 2
            col[s] = 2 - cross // 2
        dbl = {e: m for e, m in mult.items() if m > len(simple[e])}
        if verbose:
            print(f"        new tour uses beyond 2x: {dbl}  (edge: multiplicity; capacity in 2x is {[len(simple[e]) for e in dbl]})")
        A = np.hstack([A, col[:, None]])
        it += 1
        if it > 200:
            return pst, (lower, upper), it, A.shape[1] - H.shape[1]


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        p = ast.literal_eval(arg); N = len(p)
        E = graph(p, N)
        print(f"CV graph N={N}, partner tuple {p}")
        pst, rho, it, added = rhoT(N, E)
        print(f"   p*(2x) = {pst},  2 - p* = {2-pst};   rho_T(x) = {rho}   [{it} pricing rounds, {added} tours with doubling added]")
        if not isinstance(rho, tuple):
            print("   ==> " + ("inside 2x LOSES NOTHING at this x" if rho == 2 - pst else f"STRICT: doubling a half-edge helps, by {2-pst-rho} = {float(2-pst-rho):.6f}"))
