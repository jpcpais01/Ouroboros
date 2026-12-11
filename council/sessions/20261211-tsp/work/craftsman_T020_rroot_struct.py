"""CRAFTSMAN T020: R(4/3) and R(3/2) (VISIONARY T015; machinery of craftsman_T016_rroot.py: exact UPPER certificates,
every root, every extreme d) on structured larger instances chosen by the rho_infinity data: instances with a 3-cut of
1-paths (the only 4/3-tight configuration in the compactified limit), ladders, truncations.
  trunc     : truncated tetrahedron (4 half-triangles, 6 one-edges), plain and with s one-edges subdivided
  ladder r  : the core L_r of Law 1, plain and with every chord subdivided once (if n <= NMAX)
  f2 type   : random core F + 2M with cycle type `type` having an all-ones 3-cut, the three cut chords subdivided once
Usage: python3 -I craftsman_T020_rroot_struct.py NMAX
"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from craftsman_T016_rroot import run_point
from craftsman_T011_core import tight_cuts

NMAX = int(sys.argv[1]); rng = random.Random(2026); M = [Fr(1, 2), Fr(2, 3)]
tot = {mu: dict(total=0, upper=0, lower=0, flo=0) for mu in M}; ninst = 0


def subdivide(n, half, one, which):
    """each 1-edge with index in `which` gets one inner vertex"""
    out = []
    for i, (a, b) in enumerate(one):
        if i in which:
            out += [(a, n), (n, b)]; n += 1
        else:
            out.append((a, b))
    return n, out


def go(name, n, half, one):
    global ninst
    if n > NMAX:
        print(f"{name}: n = {n} > {NMAX}, skipped", flush=True); return
    edges = [(min(a, b), max(a, b)) for a, b in half + one]; x = [Fr(1, 2)] * len(half) + [Fr(1)] * len(one)
    o = run_point(f"{name} n={n}", n, edges, x, M, rng); ninst += 1
    for mu in M:
        for k in tot[mu]:
            tot[mu][k] += o[mu][k]


# truncated tetrahedron
idx = {}
for i in range(4):
    for j in range(4):
        if i != j:
            idx[(i, j)] = len(idx)
half = []
for i in range(4):
    o = [j for j in range(4) if j != i]
    half += [(idx[(i, a)], idx[(i, b)]) for a, b in itertools.combinations(o, 2)]
one = [(idx[(i, j)], idx[(j, i)]) for i, j in itertools.combinations(range(4), 2)]
go("truncated tetrahedron", 12, half, one)
n2, one2 = subdivide(12, half, one, {0, 5}); go("truncated tetrahedron, 2 opposite one-edges subdivided", n2, half, one2)
n2, one2 = subdivide(12, half, one, {0, 1, 2}); go("truncated tetrahedron, 3 one-edges at a triangle subdivided", n2, half, one2)
# ladders
for r in (1, 2, 3):
    N = 2 * r + 6
    half = [(i, (i + 1) % N) for i in range(N)]
    one = [(0, 3), (1, 4 + r), (2, 5 + r)] + [(i, N + 3 - i) for i in range(4, 4 + r)]
    go(f"ladder core L_{r}", N, half, one)
    n2, one2 = subdivide(N, half, one, set(range(len(one)))); go(f"ladder core L_{r}, every chord subdivided once", n2, half, one2)
    n2, one2 = subdivide(N, half, one, {0, 1, 2}); go(f"ladder core L_{r}, chords 03, 1k, 2(k+1) subdivided once", n2, half, one2)
# 2-factor cores with an all-ones 3-cut
for part in ((5, 3), (7, 3), (5, 5), (4, 3, 3), (3, 3, 3)):
    N = sum(part); half = []; comp = []; s = 0
    for ci, L in enumerate(part):
        half += [(s + i, s + (i + 1) % L) for i in range(L)]; comp += [ci] * L; s += L
    hs = set((min(a, b), max(a, b)) for a, b in half); found = 0; tries = 0
    while found < 2 and tries < 20000:
        tries += 1
        if N % 2:
            break
        perm = list(range(N)); rng.shuffle(perm)
        one = [(min(perm[2 * i], perm[2 * i + 1]), max(perm[2 * i], perm[2 * i + 1])) for i in range(N // 2)]
        if any(e in hs for e in one):
            continue
        E = [(min(a, b), max(a, b)) for a, b in half] + [e for e in one for _ in range(2)]
        if tight_cuts(N, E) is None:
            continue
        cut = None
        for mask in range(1, 1 << (len(part) - 1)):
            c = [i for i, (u, v) in enumerate(one) if ((mask >> comp[u]) ^ (mask >> comp[v])) & 1]
            if len(c) == 3:
                cut = c; break
        if cut is None:
            continue
        found += 1
        n2, one2 = subdivide(N, half, one, set(cut))
        go(f"F+2M type {part} chords {one}, 3-cut chords subdivided once", n2, half, one2)
print(f"# SUMMARY: {ninst} instances; " + "; ".join(f"mu={mu}: {tot[mu]}" for mu in M), flush=True)
