#!/usr/bin/env python3
"""ECR2(G;a,b): distributions over removable cycle systems R with a in R, b not in R; max p with P[f in R]>=p, f not in {a,b}.
Also the 'lifting' check: for each (G,e=uv) and each partner w of e at v, split off (uv,vw)+(other two) -> G_w with
a = new edge u-w, b = new edge joining the other two neighbours; record p(G_w;a,b).
Usage: python3 heretic_idea_ecr2.py NMAX SAMPLES SEED"""
import sys, random, numpy as np
from collections import Counter
from scipy.optimize import linprog
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from heretic_idea_removal import rand_multi, is_4ec, canon_key, removable_systems

def lp2(m, Rs, a, b):
    Rs = [R for R in Rs if (R >> a) & 1 and not (R >> b) & 1]
    if not Rs: return -1.0
    rows = [f for f in range(m) if f not in (a, b)]
    A = np.zeros((len(rows), len(Rs) + 1))
    for j, R in enumerate(Rs):
        for r, f in enumerate(rows):
            if (R >> f) & 1: A[r, j] = -1.0
    A[:, -1] = 1.0
    c = np.zeros(len(Rs) + 1); c[-1] = -1.0
    Aeq = np.ones((1, len(Rs) + 1)); Aeq[0, -1] = 0
    res = linprog(c, A_ub=A, b_ub=np.zeros(len(rows)), A_eq=Aeq, b_eq=[1.0],
                  bounds=[(0, None)] * len(Rs) + [(None, None)], method='highs')
    return -res.fun if res.status == 0 else -1.0

nmax, samples, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
for n in range(3, nmax + 1):
    seen = set(); allpairs = Counter(); disj = Counter(); ngr = 0
    for _ in range(samples):
        edges = rand_multi(n, rng)
        if edges is None or not is_4ec(n, edges): continue
        key = canon_key(n, edges)
        if key in seen: continue
        seen.add(key); ngr += 1
        m = len(edges); Rs = removable_systems(n, edges)
        for a in range(m):
            for b in range(m):
                if a == b: continue
                p = round(lp2(m, Rs, a, b), 4)
                allpairs[p] += 1
                if not (set(edges[a]) & set(edges[b])): disj[p] += 1
    print(f"n={n} graphs={ngr}\n   all (a,b): {sorted(allpairs.items())}\n   vertex-disjoint a,b: {sorted(disj.items())}", flush=True)
