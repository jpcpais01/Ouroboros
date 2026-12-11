"""HERETIC T027: numerical cross-check of the s-t Wolsey lemma (two-parity lemma) and Theorem PT.
Lemma: z a point of the s-t path LP, W an even vertex set, c >= 0 on supp(z):
        minjoin_W(c) + minjoin_{W xor {s,t}}(c) <= c.z      (joins inside supp(z))
Theorem PT: metric c, T a minimum spanning tree, P = T + min (odd(T) xor {s,t})-join, C = T + min odd(T)-join:
        c(P) + c(C) <= 3 LP_path(c),  hence OPT_P + OPT_C <= 3 LP_path.
Float LP (HiGHS) for the path LP; everything else exact combinatorial DP on floats. Tolerance 1e-7.
"""
import itertools, random, sys
import numpy as np
from scipy.optimize import linprog

def path_lp(n, c, s, t):
    E = [(i, j) for i in range(n) for j in range(i + 1, n)]
    idx = {e: k for k, e in enumerate(E)}
    cost = [c[i][j] for (i, j) in E]
    Aeq, beq = [], []
    for v in range(n):
        row = [0.0] * len(E)
        for (i, j) in E:
            if v in (i, j): row[idx[(i, j)]] = 1.0
        Aeq.append(row); beq.append(1.0 if v in (s, t) else 2.0)
    Aub, bub = [], []
    for mask in range(1, 2 ** n - 1):
        if not (mask & 1): continue            # one side per cut (the side containing vertex 0)
        ins = (mask >> s) & 1; int_ = (mask >> t) & 1
        rhs = 1.0 if ins != int_ else 2.0
        row = [0.0] * len(E)
        for (i, j) in E:
            if ((mask >> i) & 1) != ((mask >> j) & 1): row[idx[(i, j)]] = -1.0
        Aub.append(row); bub.append(-rhs)
    r = linprog(cost, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
    assert r.status == 0
    z = {e: r.x[idx[e]] for e in E if r.x[idx[e]] > 1e-9}
    return r.fun, z

def closure(n, w):                      # all-pairs shortest paths, w[i][j]=inf if no edge
    d = [row[:] for row in w]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]: d[i][j] = d[i][k] + d[k][j]
    return d

def all_matchings(n, d):                # mm[mask] = min perfect matching on mask (even popcount) under d
    INF = float("inf"); mm = [INF] * (1 << n); mm[0] = 0.0
    for mask in range(1, 1 << n):
        if bin(mask).count("1") % 2: continue
        i = (mask & -mask).bit_length() - 1
        rest = mask ^ (1 << i); best = INF; m2 = rest
        while m2:
            j = (m2 & -m2).bit_length() - 1; m2 ^= 1 << j
            v = d[i][j] + mm[rest ^ (1 << j)]
            if v < best: best = v
        mm[mask] = best
    return mm

def held_karp(n, c, s, t=None):         # t None: closed tour from s; else Hamiltonian s-t path
    INF = float("inf"); dp = [[INF] * n for _ in range(1 << n)]; dp[1 << s][s] = 0.0
    for mask in range(1 << n):
        for v in range(n):
            cur = dp[mask][v]
            if cur == INF: continue
            for u in range(n):
                if mask >> u & 1: continue
                nv = cur + c[v][u]
                if nv < dp[mask | 1 << u][u]: dp[mask | 1 << u][u] = nv
    full = (1 << n) - 1
    if t is None: return min(dp[full][v] + c[v][s] for v in range(n) if v != s)
    return dp[full][t]

def mst(n, c):
    inT = [False] * n; inT[0] = True; edges = []; deg = [0] * n; tot = 0.0
    best = [(c[0][v], 0) for v in range(n)]
    for _ in range(n - 1):
        v = min((u for u in range(n) if not inT[u]), key=lambda u: best[u][0])
        tot += best[v][0]; edges.append((best[v][1], v)); deg[v] += 1; deg[best[v][1]] += 1; inT[v] = True
        for u in range(n):
            if not inT[u] and c[v][u] < best[u][0]: best[u] = (c[v][u], v)
    return tot, deg

def run(n, trials, seed, kind):
    rng = random.Random(seed); worstL = 0.0; worstS = 0.0; worstPT = 0.0; worstpq = 0.0; nW = 0; hist = []
    for tr in range(trials):
        if kind == "euclid":
            pts = [(rng.random(), rng.random()) for _ in range(n)]
            c = [[((a[0]-b[0])**2 + (a[1]-b[1])**2) ** .5 for b in pts] for a in pts]
        elif kind == "graphic":           # shortest-path metric of a random connected sparse graph, weights 1..3
            INF = float("inf"); w = [[INF] * n for _ in range(n)]
            for i in range(n): w[i][i] = 0.0
            perm = list(range(n)); rng.shuffle(perm)
            for a, b in zip(perm, perm[1:]):
                w[a][b] = w[b][a] = float(rng.randint(1, 3))
            for _ in range(rng.randint(1, n)):
                a, b = rng.sample(range(n), 2); w[a][b] = w[b][a] = min(w[a][b], float(rng.randint(1, 3)))
            c = closure(n, w)
        else:                             # random metric closure
            w = [[0.0] * n for _ in range(n)]
            for i in range(n):
                for j in range(i + 1, n): w[i][j] = w[j][i] = rng.random() ** 3 + 0.01
            c = closure(n, w)
        s, t = rng.sample(range(n), 2); st = (1 << s) | (1 << t)
        lp, z = path_lp(n, c, s, t)
        # (1) metric form: min W-join = min matching on W
        mm = all_matchings(n, c)
        for W in range(1 << n):
            if bin(W).count("1") % 2: continue
            r = (mm[W] + mm[W ^ st]) / lp; nW += 1
            if r > worstL: worstL = r
        # (2) support form: random cost >= 0 on supp(z), joins inside supp(z)
        INF = float("inf"); w2 = [[INF] * n for _ in range(n)]
        for i in range(n): w2[i][i] = 0.0
        cz = 0.0
        for (i, j), val in z.items():
            cc = rng.choice([0.0, 1.0, rng.random(), 5 * rng.random()]); w2[i][j] = w2[j][i] = cc; cz += cc * val
        d2 = closure(n, w2); mm2 = all_matchings(n, d2)
        if cz > 1e-9:
            for W in range(1 << n):
                if bin(W).count("1") % 2: continue
                r = (mm2[W] + mm2[W ^ st]) / cz
                if r > worstS: worstS = r
        # (3) Theorem PT on one MST
        cT, deg = mst(n, c); odd = sum(1 << v for v in range(n) if deg[v] % 2)
        P = cT + mm[odd ^ st]; C = cT + mm[odd]
        worstPT = max(worstPT, (P + C) / lp)
        p = held_karp(n, c, s, t) / lp; q = held_karp(n, c, s) / lp
        worstpq = max(worstpq, p + q); hist.append((p, q))
        assert q >= 1 - 1e-7, ("Lemma B violated", q)
    print(f"n={n} kind={kind} trials={trials}: lemma metric max (jW+jW')/LP = {worstL:.9f} over {nW} (instance,W) pairs; "
          f"support form max = {worstS:.9f}; (c(P_H)+c(C_H))/LP max = {worstPT:.6f}; max p+q = {worstpq:.6f}; "
          f"max p = {max(h[0] for h in hist):.6f}; max 2p+q = {max(2*h[0]+h[1] for h in hist):.6f}; min q = {min(h[1] for h in hist):.6f}")
    assert worstL <= 1 + 1e-7 and worstS <= 1 + 1e-7 and worstPT <= 3 + 1e-7 and worstpq <= 3 + 1e-7

if __name__ == "__main__":
    for n, tr in ((5, 300), (6, 300), (7, 200), (8, 120), (9, 40)):
        for kind in ("euclid", "closure", "graphic"):
            run(n, tr, 1000 * n + len(kind), kind)
    print("ALL CHECKS PASSED")
