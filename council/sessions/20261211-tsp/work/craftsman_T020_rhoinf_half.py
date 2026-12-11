"""CRAFTSMAN T020: rho_infinity on ALL half-integral subtour points with n <= NMAX (not only vertices):
x = G/2 for every 4-regular 4-edge-connected multigraph G (exhaustive `all_mult` of the INTUITIONIST), D = the doubled
edges (x = 1).  x and all its subdivisions are feasible subtour points, so rho_inf(x) > 4/3 would refute the four-thirds
conjecture.  Also tests Law 2 (rho_inf = 4/3 iff a 3-cut of 1-edges between fractional components; isolated vertices
of the fractional graph are components).  Random 4-regular 4-edge-connected multigraphs for larger n with `rand`.
Usage: python3 craftsman_T020_rhoinf_half.py exh NMIN NMAX | rand n samples seed
"""
import sys, time, random
from fractions import Fraction as Fr
from collections import Counter
from craftsman_T011_core import tight_cuts
from craftsman_T020_rhoinf_chp import rho_x
from intuitionist_T00X_cycle_removal import all_mult, edges_from_mult, random_mult, canon_key


def analyse(n, M):
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if M[i][j]]
    x = [Fr(M[i][j], 2) for (i, j) in edges]
    par = list(range(n))

    def find(v):
        while par[v] != v:
            par[v] = par[par[v]]; v = par[v]
        return v
    for (u, v), xe in zip(edges, x):
        if xe < 1:
            par[find(u)] = find(v)
    roots = sorted(set(find(v) for v in range(n))); lab = {r: i for i, r in enumerate(roots)}; k = len(roots)
    ones = [(lab[find(u)], lab[find(v)]) for (u, v), xe in zip(edges, x) if xe == 1]
    kodd = None
    for mask in range(1, 1 << (k - 1)):
        b = sum(1 for a, c in ones if ((mask >> a) ^ (mask >> c)) & 1)
        if b % 2 == 1 and (kodd is None or b < kodd):
            kodd = b
    LI, UI, _ = rho_x(n, edges, x, any(v == 1 for v in x))
    return kodd, LI, UI


def report(tag, res, t0):
    tab = Counter((k, u) for k, l, u in res)
    print(f"{tag}: {len(res)} graphs; uncertified {sum(l != u for k, l, u in res)}; max rho_inf = {max(u for k, l, u in res)};"
          f" above 4/3: {sum(u > Fr(4, 3) for k, l, u in res)};  Law 2 violations: {sum((k == 3) != (u == Fr(4, 3)) for k, l, u in res)};"
          f"  Lemma P violations: {sum(k is not None and u < 1 + Fr(1, k) for k, l, u in res)}  [{time.time()-t0:.0f}s]")
    print("   (smallest odd all-ones cut, rho_inf): count  ", ", ".join(f"({a}, {b}): {c}" for (a, b), c in sorted(tab.items(), key=lambda t: (t[0][0] or 0, t[0][1]))), flush=True)


if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'exh':
        for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            res = []
            for M in all_mult(n):
                if tight_cuts(n, edges_from_mult(M)) is None:
                    continue
                res.append(analyse(n, M))
            report(f"n={n} exhaustive", res, t0)
    else:
        n, samples, seed = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); rng = random.Random(seed); seen = set(); res = []
        for _ in range(samples):
            M = random_mult(n, rng)
            if M is None or tight_cuts(n, edges_from_mult(M)) is None:
                continue
            key = tuple(map(tuple, M))                     # labelled dedupe only (canon_key is brute force, n <= 8)
            if key in seen:
                continue
            seen.add(key); r = analyse(n, M); res.append(r)
            if r[2] > Fr(4, 3):
                print("   !!! rho_inf > 4/3:", M, r, flush=True)
        report(f"n={n} random (seed {seed}, {samples} draws)", res, t0)
