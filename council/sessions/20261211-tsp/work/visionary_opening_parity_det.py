"""Check: for a lambda-weighted random spanning tree T, E[(-1)^{|T cap delta(S)|}] = det L^(S) / det L
(reduced Laplacians; L^(S) has the weights of the edges of delta(S) negated), and
P[S1,S2 both even] = (1 + chi(S1) + chi(S2) + chi(S1 xor S2))/4.  Brute force over spanning trees."""
import itertools, random
import numpy as np
random.seed(1)
n = 7
edges = [(u, v) for u in range(n) for v in range(u+1, n) if random.random() < 0.6]
lam = {e: random.uniform(0.2, 2.0) for e in edges}
def lap(sign):
    L = np.zeros((n, n))
    for (u, v) in edges:
        w = lam[(u, v)] * sign((u, v))
        L[u, u] += w; L[v, v] += w; L[u, v] -= w; L[v, u] -= w
    return np.linalg.det(L[1:, 1:])
def trees():
    for T in itertools.combinations(edges, n-1):
        par = list(range(n))
        def f(a):
            while par[a] != a: a = par[a]
            return a
        ok = True
        for (u, v) in T:
            a, b = f(u), f(v)
            if a == b: ok = False; break
            par[a] = b
        if ok: yield T
TS = list(trees()); W = np.array([np.prod([lam[e] for e in T]) for T in TS]); W /= W.sum()
cut = lambda S: (lambda e: -1 if ((e[0] in S) != (e[1] in S)) else 1)
def chi_det(S): return lap(cut(S)) / lap(lambda e: 1)
def par(T, S): return sum(1 for e in T if (e[0] in S) != (e[1] in S)) % 2
S1, S2 = {0, 2, 3}, {3, 4}
for S in (S1, S2, S1 ^ S2):
    bf = sum(w * (-1) ** par(T, S) for T, w in zip(TS, W))
    print(sorted(S), "brute", round(bf, 12), "det", round(chi_det(S), 12))
both = sum(w for T, w in zip(TS, W) if par(T, S1) == 0 and par(T, S2) == 0)
print("P[both even] brute", round(both, 12), "formula", round((1 + chi_det(S1) + chi_det(S2) + chi_det(S1 ^ S2)) / 4, 12), "trees", len(TS))
