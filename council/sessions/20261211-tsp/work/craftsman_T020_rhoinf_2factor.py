"""CRAFTSMAN T020: targeted hunt for rho_infinity > 4/3 on half-integral cores with SEVERAL fractional components.
Core: a 2-factor F on N vertices (cycles of prescribed lengths >= 3, x = 1/2) plus a perfect matching M (x = 1) with no
chord parallel to a cycle edge, G = F + 2M 4-edge-connected.  (C + 2M is the case of one cycle.)  D = M, theta = 1.
For every partition of N into >= 2 parts >= 3: random matchings.  Records the smallest odd all-ones cut kodd, rho_inf,
Law 2 (rho_inf = 4/3 iff kodd = 3) and Lemma P (rho_inf >= 1 + 1/kodd).
Usage: python3 craftsman_T020_rhoinf_2factor.py N samples_per_partition seed
"""
import sys, time, random
from fractions import Fraction as Fr
from collections import Counter
from craftsman_T011_core import tight_cuts
from craftsman_T020_rhoinf import rho_core


def partitions(n, mn=3, mx=None):
    mx = mx or n
    if n == 0:
        yield (); return
    for k in range(min(n, mx), mn - 1, -1):
        for rest in partitions(n - k, mn, k):
            yield (k,) + rest


N, samples, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
tot = Counter(); above = 0; viol2 = 0; violP = 0; nb = 0; ngr = 0; seen = set(); bypart = {}
for part in partitions(N):
    if len(part) < 2:
        continue
    half = []; comp = []; s = 0
    for ci, L in enumerate(part):
        half += [(s + i, s + (i + 1) % L) for i in range(L)]; comp += [ci] * L; s += L
    hs = set((min(a, b), max(a, b)) for a, b in half)
    done = 0; tries = 0
    while done < samples and tries < 60 * samples:
        tries += 1
        perm = list(range(N)); rng.shuffle(perm)
        one = [(min(perm[2 * i], perm[2 * i + 1]), max(perm[2 * i], perm[2 * i + 1])) for i in range(N // 2)]
        if any(e in hs for e in one) or (part, tuple(sorted(one))) in seen:
            continue
        E = [(min(a, b), max(a, b)) for a, b in half] + [e for e in one for _ in range(2)]
        if tight_cuts(N, E) is None:
            continue
        seen.add((part, tuple(sorted(one)))); done += 1; ngr += 1
        k = len(part); kodd = None
        for mask in range(1, 1 << (k - 1)):
            b = sum(1 for (u, v) in one if ((mask >> comp[u]) ^ (mask >> comp[v])) & 1)
            if b % 2 == 1 and (kodd is None or b < kodd):
                kodd = b
        LB, UB, nc = rho_core(N, half, one, 'inf')
        nb += LB != UB; tot[(kodd, UB)] += 1
        bypart.setdefault(part, []).append(UB)
        if UB > Fr(4, 3):
            above += 1; print("   !!! rho_inf > 4/3:", part, one, LB, UB, flush=True)
        viol2 += (kodd == 3) != (UB == Fr(4, 3)); violP += kodd is not None and UB < 1 + Fr(1, kodd)
print(f"N={N}: {ngr} cores F + 2M with >= 2 cycles ({samples} random matchings per cycle type, seed {seed}); uncertified {nb};"
      f" rho_inf > 4/3: {above};  Law 2 violations: {viol2};  Lemma P violations: {violP}  [{time.time()-t0:.0f}s]")
print("   (kodd, rho_inf): count  ", ", ".join(f"({a}, {b}): {c}" for (a, b), c in sorted(tot.items(), key=lambda t: (t[0][0] or 0, t[0][1]))))
print("   max rho_inf by cycle type: ", ", ".join(f"{p}: {max(v)} ({len(v)})" for p, v in bypart.items()), flush=True)
