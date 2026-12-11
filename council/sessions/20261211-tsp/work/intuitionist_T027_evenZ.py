"""INTUITIONIST T027: cubic cores F + 2M (1/2-edges = 2-factor F with given cycle type, 1-edges = perfect matching M).
Tours with NO doubled 1/2-edge are exactly  F_Z = Z + 2(M \\ Z),  Z an even subgraph of the cubic graph H = F u M with
Z u M connected.  rho_Z  = min rho : law on such Z with P[e in Z] >= 2-rho (e in M), P[f in Z] <= rho/2 (f in F).
rho_PM = the same with Z restricted to 2-factors of H (complements of perfect matchings: the 'matching law').
rho_HM = the same with Z restricted to Hamiltonian cycles containing M.
Compared with the Craftsman's exact rho_infinity (which also allows doubled 1/2-edges).
Usage: python3 intuitionist_T027_evenZ.py "4,4,4" samples seed
"""
import sys, random
from collections import Counter
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from craftsman_T011_core import tight_cuts
from craftsman_T020_rhoinf import rho_core

part = tuple(int(t) for t in sys.argv[1].split(',')); samples = int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
N = sum(part); half = []; s = 0
for L in part:
    half += [(s + i, s + (i + 1) % L) for i in range(L)]; s += L
hs = set((min(a, b), max(a, b)) for a, b in half)


def even_subgraphs(E):
    par = list(range(N)); tree = []; cot = []
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    adj = {v: [] for v in range(N)}
    for i, (a, b) in enumerate(E):
        fa, fb = f(a), f(b)
        if fa != fb:
            par[fa] = fb; tree.append(i); adj[a].append((b, i)); adj[b].append((a, i))
        else:
            cot.append(i)
    basis = []
    for i in cot:
        a, b = E[i]; prev = {a: None}; st = [a]
        while st:
            u = st.pop()
            for v, j in adj[u]:
                if v not in prev:
                    prev[v] = (u, j); st.append(v)
        m = 1 << i; u = b
        while prev[u] is not None:
            u, j = prev[u]; m ^= 1 << j
        basis.append(m)
    out = [0]
    for b in basis:
        out += [z ^ b for z in out]
    return out


def connected(mask, E):
    par = list(range(N))
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    c = N
    for i, (a, b) in enumerate(E):
        if (mask >> i) & 1:
            fa, fb = f(a), f(b)
            if fa != fb:
                par[fa] = fb; c -= 1
    return c == 1


def lp(cols, nh):
    """cols: list of masks over E = half + one. min rho."""
    if not cols:
        return None
    m = len(cols); A = []; b = []
    for i in range(nh):                      # P[f in Z] - rho/2 <= 0
        A.append([float((z >> i) & 1) for z in cols] + [-0.5]); b.append(0.0)
    for i in range(nh, nh + N // 2):         # -P[e in Z] - rho <= -2
        A.append([-float((z >> i) & 1) for z in cols] + [-1.0]); b.append(-2.0)
    res = linprog([0.0] * m + [1.0], A_ub=A, b_ub=b, A_eq=[[1.0] * m + [0.0]], b_eq=[1.0],
                  bounds=[(0, None)] * m + [(1, 2)], method='highs')
    return res.x[-1] if res.status == 0 else None


done = 0; tries = 0; stat = Counter(); gapZ = 0; seen = set()
while done < samples and tries < 200 * samples:
    tries += 1
    p = list(range(N)); rng.shuffle(p)
    one = sorted((min(p[2 * i], p[2 * i + 1]), max(p[2 * i], p[2 * i + 1])) for i in range(N // 2))
    if any(e in hs for e in one) or tuple(one) in seen:
        continue
    if tight_cuts(N, [(min(a, b), max(a, b)) for a, b in half] + [e for e in one for _ in range(2)]) is None:
        continue
    seen.add(tuple(one)); done += 1
    E = half + one; nh = len(half); Mmask = sum(1 << i for i in range(nh, len(E)))
    Zs = [z for z in even_subgraphs(E) if connected(z | Mmask, E)]
    deg = lambda z: [sum(1 for i, (a, b) in enumerate(E) if (z >> i) & 1 and v in (a, b)) for v in range(N)]
    twof = [z for z in Zs if all(d == 2 for d in deg(z))]
    hamM = [z for z in twof if z & Mmask == Mmask and connected(z, E)]
    rZ, rPM, rHM = lp(Zs, nh), lp(twof, nh), lp(hamM, nh)
    LB, UB, nc = rho_core(N, half, one, 'inf')
    r = lambda t: None if t is None else str(Fr(t).limit_denominator(200))
    stat[(str(UB), r(rZ), r(rPM), r(rHM))] += 1
    gapZ += abs(rZ - float(UB)) > 1e-7
print(f"cycle type {part}: {done} cores; cores with rho_Z != rho_inf: {gapZ}")
print("   (rho_inf, rho_Z, rho_PM, rho_HM): count")
for k, c in sorted(stat.items()):
    print("   ", k, c)
