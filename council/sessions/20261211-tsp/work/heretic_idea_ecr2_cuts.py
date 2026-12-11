#!/usr/bin/env python3
"""Is ECR2(G;a,b) < 1/3 exactly when a,b lie in a common 4-edge cut?  Contingency table over all ordered pairs a!=b.
Usage: python3 heretic_idea_ecr2_cuts.py NMAX SAMPLES SEED"""
import sys, random
from collections import Counter
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from heretic_idea_removal import rand_multi, is_4ec, canon_key, removable_systems
from heretic_idea_ecr2 import lp2
def common4(n, edges, a, b):
    for mask in range(1, 1 << (n - 1)):           # vertex n-1 always outside S
        cut = [i for i, (u, v) in enumerate(edges) if ((mask >> u) & 1) != ((mask >> v) & 1)]
        if len(cut) == 4 and a in cut and b in cut:
            return True
    return False
nmax, samples, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed); tab = Counter(); ex = {}
for n in range(4, nmax + 1):
    seen = set()
    for _ in range(samples):
        edges = rand_multi(n, rng)
        if edges is None or not is_4ec(n, edges): continue
        key = canon_key(n, edges)
        if key in seen: continue
        seen.add(key); m = len(edges); Rs = removable_systems(n, edges)
        for a in range(m):
            for b in range(m):
                if a == b: continue
                p = lp2(m, Rs, a, b)
                k = (p >= 1/3 - 1e-7, common4(n, edges, a, b), bool(set(edges[a]) & set(edges[b])))
                tab[k] += 1
                ex.setdefault(k, (n, edges, edges[a], edges[b], round(p, 4)))
    print(f"up to n={n}: (ECR2 holds, common 4-cut, share a vertex) -> count")
    for k in sorted(tab): print("   ", k, tab[k])
for k in sorted(ex): print(k, ex[k])
