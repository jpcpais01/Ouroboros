"""CRAFTSMAN T034: square cores (INTUITIONIST T032 Q3a): which tight sets cut a square in two OPPOSITE edges?

Parity Lemma (proven in the turn): in a square core a tight set S whose boundary contains two opposite edges of a square K
has |S cap K| = 2, hence |S| even, hence an even number of leaving 1-edges; x(delta S) = 2 leaves only
   delta(S) = two opposite 1/2-edges of K and two opposite 1/2-edges of ONE other square K'   (a two-square necklace cut).
Consequence: ker of the tight system on the support = { sum_K eps_K alt_K : eps_K = sigma eps_K' for every necklace cut },
so x is a vertex iff the signed necklace graph on the squares has no balanced component; a square vertex ALWAYS has
two-square necklace cuts (every square lies in one), and 'only three-square cuts' is impossible.
This script checks both statements exhaustively on random square cores: all tight sets by brute force, vertex by exact rank.
Usage: python3 craftsman_T034_square_vertex.py r samples seed
"""
import sys, random
from collections import Counter
import numpy as np
from craftsman_T034_necklace import tight_rows, rank_exact

r, samples, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); n = 4 * r; rng = random.Random(seed)
half = [(4 * k + i, 4 * k + (i + 1) % 4) if i < 3 else (4 * k, 4 * k + 3) for k in range(r) for i in range(4)]   # ab, bc, cd, ad
hs = set(half); st = Counter(); seen = set()
while st['cores'] < samples and st['tries'] < 200 * samples:
    st['tries'] += 1
    perm = list(range(n)); rng.shuffle(perm)
    one = sorted((min(perm[2 * i], perm[2 * i + 1]), max(perm[2 * i], perm[2 * i + 1])) for i in range(n // 2))
    if any(e in hs for e in one) or tuple(one) in seen:
        continue
    seen.add(tuple(one))
    R, mn = tight_rows(n, half, one)
    if mn < 4:
        continue
    st['cores'] += 1
    vertex = rank_exact(R) == len(half) + len(one)
    # classify tight cuts by their 1/2-edges per square; collect necklace relations
    par = list(range(2 * r))                       # signed union-find: node 2k = +eps_k, 2k+1 = -eps_k

    def find(v):
        while par[v] != v:
            par[v] = par[par[v]]; v = par[v]
        return v
    bad_type = 0; neck = 0
    for row in R:
        hrow = row[:4 * r].reshape(r, 4); nones = int(row[4 * r:].sum()); opp = []
        for k in range(r):
            pat = tuple(hrow[k])
            if pat in ((1, 0, 1, 0), (0, 1, 0, 1)):
                opp.append((k, 0 if pat[0] else 1))          # which opposite pair: sign of the alternating vector on it
        if not opp:
            continue
        if not (len(opp) == 2 and nones == 0 and int(hrow.sum()) == 4):
            bad_type += 1; continue
        neck += 1
        (k1, s1), (k2, s2) = opp                              # relation: (-1)^s1 eps_k1 + (-1)^s2 eps_k2 = 0
        a, b = (2 * k1, 2 * k2 + 1) if s1 == s2 else (2 * k1, 2 * k2)
        par[find(a)] = find(b); par[find(a ^ 1)] = find(b ^ 1)
    # eps_k forced to 0 iff +eps_k ~ -eps_k ; propagate: component unbalanced iff some k in it has find(2k) == find(2k+1)
    unbalanced = set(find(2 * k) for k in range(r) if find(2 * k) == find(2 * k + 1))
    pred_vertex = all(find(2 * k) in unbalanced for k in range(r))
    st['tight sets with an opposite pair that are NOT two-square necklace cuts'] += bad_type
    st['vertex'] += vertex; st['vertex prediction wrong'] += (vertex != pred_vertex)
    st['vertices without any necklace cut'] += (vertex and neck == 0)
    st['cores with no necklace cut (H3)'] += (neck == 0); st['H3 and vertex'] += (neck == 0 and vertex)
print(f"r={r} (n={n}), seed {seed}: {dict(st)}", flush=True)
