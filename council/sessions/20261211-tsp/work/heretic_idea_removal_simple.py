#!/usr/bin/env python3
"""ECR test on random SIMPLE 4-regular 4-edge-connected graphs (n=12..14); reports how many have no proper 4-cut
is not computed here; just p*_e for every edge.  Usage: python3 heretic_idea_removal_simple.py N COUNT SEED"""
import sys, time, networkx as nx
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from heretic_idea_removal import removable_systems, lp_cover, is_4ec
n, cnt, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
t0 = time.time(); lo = 9; hi = -1; pairs = 0; graphs = 0
for i in range(cnt):
    G = nx.random_regular_graph(4, n, seed=seed + i)
    edges = sorted((min(u, v), max(u, v)) for u, v in G.edges())
    if not is_4ec(n, edges):
        continue
    Rs = removable_systems(n, edges); graphs += 1
    for e in range(len(edges)):
        p = lp_cover(len(edges), Rs, designated=e); p = -1 if p is None else p
        lo = min(lo, p); hi = max(hi, p); pairs += 1
    print(f"n={n} graph {i}: |R|={len(Rs)}  running min p*_e={lo:.6f} max={hi:.6f}  t={time.time()-t0:.0f}s", flush=True)
print(f"SUMMARY n={n} graphs={graphs} pairs={pairs} min={lo:.6f} max={hi:.6f}")
