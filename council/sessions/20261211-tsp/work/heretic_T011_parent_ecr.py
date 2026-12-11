#!/usr/bin/env python3
"""ECR on the parent graph G+ of the ECR2' counterexample: G+ = G - a - b + v, v ~ 0,1,2,(last).  For each designated e,
p*_e (should be 1/3 if ECR survives), plus proper 4-cuts through v (should be none)."""
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from heretic_idea_removal import removable_systems, is_4ec
from heretic_T011_typed import solve
for L in (4, 6, 8):
    last = 3 + L; v = last + 1; n = v + 1
    E = [(0, 1), (0, 2), (0, last), (1, last - 1), (1, last), (last - 1, last)]
    for i in range(2, last - 1): E += [(i, i + 1)] * 2
    E += [(0, v), (1, v), (2, v), (last, v)]
    deg = [0] * n
    for x, y in E: deg[x] += 1; deg[y] += 1
    assert all(d == 4 for d in deg) and is_4ec(n, E)
    Rs = removable_systems(n, E); m = len(E); vals = []
    for e in range(m):
        R1 = [R for R in Rs if (R >> e) & 1]
        vals.append(round(solve([((lambda R, f=f: (R >> f) & 1), 1.0) for f in range(m) if f != e], R1), 5))
    print(f"L={L} n={n} |R|={len(Rs)}  ECR p*_e over all {m} edges: min={min(vals)} max={max(vals)}  (edges at v: {vals[-4:]})", flush=True)
