#!/usr/bin/env python3
"""HERETIC T011: 'infinite-chain expansions'.  G 4-regular; each vertex w optionally marked with a pairing M_w of its
4 edges (= w replaced by an arbitrarily long doubled path, edges of M_w's two classes at the two ends).
By the chain law (proven in the turn) the limit L->infinity of 'all marginals >= p' on the expanded graph is:
   marginals >= p on E(G)  and  P[ R cap delta(w) is a pair of M_w or empty ] <= 1 - 2p ... (for p=1/3: cross mass >= 2/3).
We compute p*(G, marks) = max p with marginals >= p and cross mass >= 2p (so p*=1/3 <-> ECR-level holds in the limit),
 (i) undesignated, (ii) with a designated edge e in R always (ECR).
Usage: python3 heretic_T011_marks.py name [maxassign]"""
import sys, itertools, random, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from heretic_idea_removal import removable_systems
from heretic_T011_typed import GR, star, solve
name = sys.argv[1]; n, edges = GR[name]; m = len(edges); st = star(n, edges)
Rs_all = removable_systems(n, edges)
pairings = lambda s: [((s[0], s[1]), (s[2], s[3])), ((s[0], s[2]), (s[1], s[3])), ((s[0], s[3]), (s[1], s[2]))]
def markrow(w, k):
    M = pairings(st[w])[k]; par = {sum(1 << f for f in pr) for pr in M}; wmask = sum(1 << f for f in st[w])
    return ((lambda R: 0 if (R & wmask) == 0 or (R & wmask) in par else 1), 2.0)
allm = list(itertools.product(range(4), repeat=n))   # 3 = unmarked
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
rng = random.Random(7)
if len(allm) > mx: allm = rng.sample(allm, mx)
from collections import Counter
hist = Counter(); worst = (9, None); histe = Counter(); worste = (9, None, None)
for mk in allm:
    rows = [((lambda R, f=f: (R >> f) & 1), 1.0) for f in range(m)] + [markrow(w, k) for w, k in enumerate(mk) if k < 3]
    p = solve(rows, Rs_all); hist[round(p, 4)] += 1
    if p < worst[0]: worst = (p, mk)
print(f"{name}: undesignated, {len(allm)} mark assignments: histogram of p* = {sorted(hist.items())}\n   worst {worst}", flush=True)
for mk in allm[:mx // 4 if mx < 10**9 else len(allm)]:
    for e in range(m):
        Rs = [R for R in Rs_all if (R >> e) & 1]
        rows = [((lambda R, f=f: (R >> f) & 1), 1.0) for f in range(m) if f != e] + [markrow(w, k) for w, k in enumerate(mk) if k < 3]
        p = solve(rows, Rs); histe[round(p, 4)] += 1
        if p < worste[0]: worste = (p, mk, edges[e])
print(f"{name}: designated edge (ECR): histogram of p*_e = {sorted(histe.items())}\n   worst {worste}", flush=True)
