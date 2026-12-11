"""INTUITIONIST: the Wagner core (C_8 + antipodal chords): the optimal law over tours F_Z = Z + 2(M \\ Z), Z even, Z u M connected."""
import sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
N = 8; half = [(i, (i + 1) % 8) for i in range(8)]; one = [(i, i + 4) for i in range(4)]; E = half + one; nh = 8
def conn(mask):
    par = list(range(N))
    def f(a):
        while par[a] != a: a = par[a]
        return a
    c = N
    for i, (a, b) in enumerate(E):
        if (mask >> i) & 1:
            fa, fb = f(a), f(b)
            if fa != fb: par[fa] = fb; c -= 1
    return c == 1
Mmask = sum(1 << i for i in range(nh, 12))
Zs = []
for z in range(1 << 12):
    deg = [0] * N
    for i, (a, b) in enumerate(E):
        if (z >> i) & 1: deg[a] += 1; deg[b] += 1
    if all(d % 2 == 0 for d in deg) and conn(z | Mmask):
        Zs.append(z)
m = len(Zs); A = []; b = []
for i in range(nh):
    A.append([float((z >> i) & 1) for z in Zs] + [-0.5]); b.append(0.0)
for i in range(nh, 12):
    A.append([-float((z >> i) & 1) for z in Zs] + [-1.0]); b.append(-2.0)
res = linprog([0.0] * m + [1.0], A_ub=A, b_ub=b, A_eq=[[1.0] * m + [0.0]], b_eq=[1.0], bounds=[(0, None)] * m + [(1, 2)], method='highs')
print("even Z with Z u M connected:", m, " rho_Z =", Fr(res.x[-1]).limit_denominator(100))
for z, p in zip(Zs, res.x[:-1]):
    if p > 1e-9:
        print(f"  p={Fr(p).limit_denominator(100)}  C-edges {[e for i, e in enumerate(half) if (z >> i) & 1]}  chords single {[e for i, e in enumerate(one) if (z >> (nh + i)) & 1]}"
              f"  doubled {[e for i, e in enumerate(one) if not (z >> (nh + i)) & 1]}  |V(Z)|={len(set(v for i, e in enumerate(E) if (z >> i) & 1 for v in e))}")
# types of all admissible Z
from collections import Counter
print(Counter((bin(z & Mmask).count('1'), bin(z & ~Mmask).count('1')) for z in Zs))
