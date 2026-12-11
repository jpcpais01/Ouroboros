"""CRAFTSMAN T020: SKEPTIC's Conjecture SK-3 (T018): ECR2(G; a, b) >= 1/4 for every 4-regular 4-edge-connected
multigraph G and every ordered pair of distinct edges a != b, on the FULL class n <= NMAX (exhaustive enumeration
`all_mult` of the INTUITIONIST, deduplicated by its invariant key).
ECR2(G; a, b) = max over laws on valid R (even, G - R connected) with a in R and b not in R of min_{f != a, b} Pr[f in R].
Exact: float LP + rational primal/dual certificate (craftsman_T011_core.certify_maxmin); LB == UB proves the value.
Usage: python3 craftsman_T020_sk3.py NMIN NMAX [rand COUNT SEED]     (rand: random labelled graphs instead of the full class)
"""
import sys, time
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
from craftsman_T011_core import valid_R, tight_cuts, certify_maxmin
from intuitionist_T00X_cycle_removal import all_mult, edges_from_mult

U = np.uint64
def graphs(n):
    if RAND is None:
        yield from all_mult(n)
    else:
        import random
        from intuitionist_T00X_cycle_removal import random_mult
        rng = random.Random(RAND[1]); seen = set()
        while len(seen) < RAND[0]:
            M = random_mult(n, rng); key = tuple(map(tuple, M))
            if key in seen or tight_cuts(n, edges_from_mult(M)) is None:
                continue
            seen.add(key); yield M


RAND = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 3 and sys.argv[3] == 'rand' else None      # NMIN NMAX rand COUNT SEED
for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    t0 = time.time(); hist = Counter(); ng = 0; nb = 0; infeas = 0; below = []; argmin = None
    for M in graphs(n):
        E = edges_from_mult(M)
        if tight_cuts(n, E) is None:
            continue
        ng += 1; m = len(E); R = valid_R(n, E)
        bits = np.array([((R >> U(k)) & U(1)) for k in range(m)], dtype=np.int64)          # edges x R
        seen = {}
        for a in range(m):
            for b in range(m):
                if a == b:
                    continue
                sel = (bits[a] == 1) & (bits[b] == 0)
                if not sel.any():
                    infeas += 1; hist['infeasible'] += 1; continue
                rows = [f for f in range(m) if f not in (a, b)]
                A = np.unique(bits[rows][:, sel], axis=1)
                LB, UB, _, _ = certify_maxmin(A)
                if LB != UB:
                    nb += 1
                hist[LB] += 1
                if LB < Fr(1, 4):
                    below.append((M, E[a], E[b], LB, UB))
                if argmin is None or LB < argmin[0]:
                    argmin = (LB, M, E[a], E[b])
    num = {k: v for k, v in hist.items() if k != 'infeasible'}
    print(f"n={n}{' RANDOM labelled sample (configuration model)' if RAND else ' exhaustive'}: {ng} graphs (4-edge-connected), {sum(hist.values())} ordered pairs (a,b); uncertified {nb}; pairs with NO valid R (a in R, b not in R): {infeas}")
    print(f"   min ECR2 = {min(num)}  ({num[min(num)]} pairs);  pairs below 1/4: {len(below)} {below[:3]}")
    print("   histogram:", ", ".join(f"{k}: {v}" for k, v in sorted(num.items())))
    print(f"   argmin: a = {argmin[2]}, b = {argmin[3]}, M = {argmin[1]}   [{time.time()-t0:.0f}s]", flush=True)
