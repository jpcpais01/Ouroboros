#!/usr/bin/env python3
"""Exact certificate that ECR2(G;a,b) <= 5/16 < 1/3 for the n=8 counterexample to ECR2'.
Dual certificate: weights y_f >= 0 on edges f not in {a,b}, sum 1, with max over valid R (even, G-R connected, a in R,
b not in R) of y(R) = 5/16.  Then any distribution has min_f P[f in R] <= sum_f y_f P[f in R] = E y(R) <= 5/16.
Everything below is exact (Fractions, integer bitmasks); validity of R is recomputed independently (parity + union-find)."""
from fractions import Fraction as Fr
import itertools, numpy as np
from scipy.optimize import linprog
E = [(0, 1), (2, 7), (0, 1), (0, 2), (0, 7), (1, 6), (1, 7), (6, 7), (2, 3), (2, 3), (3, 4), (3, 4), (4, 5), (4, 5), (5, 6), (5, 6)]
n, m, a, b = 8, len(E), 0, 1
def valid(R):
    deg = [0] * n; par = list(range(n))
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for i, (u, v) in enumerate(E):
        if (R >> i) & 1: deg[u] ^= 1; deg[v] ^= 1
        else: par[find(u)] = find(v)
    return not any(deg) and len({find(v) for v in range(n)}) == 1
Rs = [R for R in range(1 << m) if (R >> a) & 1 and not (R >> b) & 1 and valid(R)]
print("valid R with a in, b out:", len(Rs))
# 4-edge-connectivity and no common 4-cut, exact brute force
mincut = min(sum(((S >> u) & 1) != ((S >> v) & 1) for u, v in E) for S in range(1, 1 << (n - 1)))
common = any(sum(((S >> u) & 1) != ((S >> v) & 1) for u, v in E) == 4 and all(((S >> E[i][0]) & 1) != ((S >> E[i][1]) & 1) for i in (a, b)) for S in range(1, 1 << (n - 1)))
print("min cut =", mincut, " a,b in a common 4-cut:", common)
rows = [f for f in range(m) if f not in (a, b)]
# dual LP: min t s.t. sum_f y_f [f in R] <= t for all R, sum y = 1, y >= 0
A = np.array([[float((R >> f) & 1) for f in rows] + [-1.0] for R in Rs])
res = linprog([0] * len(rows) + [1], A_ub=A, b_ub=np.zeros(len(Rs)), A_eq=[[1] * len(rows) + [0]], b_eq=[1], bounds=[(0, None)] * len(rows) + [(None, None)], method='highs')
y = [Fr(float(v)).limit_denominator(64) for v in res.x[:-1]]
print("float dual value", res.fun, " rationalised y:", dict(zip([f"{E[f]}#{f}" for f in rows], map(str, y))), " sum =", sum(y))
assert sum(y) == 1 and all(v >= 0 for v in y)
best = max(sum(y[k] for k, f in enumerate(rows) if (R >> f) & 1) for R in Rs)
print("EXACT: max over valid R of y(R) =", best, " => ECR2(G;a,b) <=", best, "< 1/3:", best < Fr(1, 3))
