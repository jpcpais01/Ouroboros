"""CRAFTSMAN T020: test of the '3-cut of 1-edges' law for rho_infinity on the CHP vertex lists.
For a vertex x: F = graph of fractional edges (0 < x_e < 1); a set S that is a union of connected components of
(V, F) has a boundary made of 1-edges only.  k3(x) := True iff some such S (nonempty, proper) has exactly 3 boundary edges.
Proven (parity): k3  =>  rho_inf >= 4/3.   Tested here:  rho_inf = 4/3  <=>  k3,  and rho_inf <= 4/3 always.
Also records kodd = the smallest odd boundary size over such S (then rho_inf >= 1 + 1/kodd, proven the same way).
Usage: python3 craftsman_T020_rhoinf_law.py n [n ...]
"""
import sys, itertools
from fractions import Fraction as Fr
from collections import Counter
from craftsman_T020_rhoinf_chp import read_chp, rho_x

for n in map(int, sys.argv[1:]):
    V = read_chp(f"/tmp/tsp/dl/vertices{n}.txt", n)
    tab = Counter(); viol = 0; above = 0
    for edges, x in V:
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
        ones = [(a, b) for a, b in ones if a != b]
        kodd = None
        for mask in range(1, 1 << (k - 1)):
            b = sum(1 for a, c in ones if ((mask >> a) ^ (mask >> c)) & 1)
            if b % 2 == 1 and (kodd is None or b < kodd):
                kodd = b
        if any(xe == 1 for xe in x):
            LI, UI, _ = rho_x(n, edges, x, True)
        else:
            LI, UI, _ = rho_x(n, edges, x, False)
        assert LI == UI
        tab[(kodd, UI)] += 1
        above += UI > Fr(4, 3)
        viol += (kodd == 3) != (UI == Fr(4, 3))
        if kodd is not None and UI < 1 + Fr(1, kodd):
            print("   !!! parity bound violated", edges, x, kodd, UI)
    print(f"n={n}: {len(V)} vertices;  rho_inf > 4/3: {above};  violations of [rho_inf = 4/3 <=> a 3-cut of 1-edges between fractional components]: {viol}")
    print("   (smallest odd all-ones cut, rho_inf): count  ", ", ".join(f"({a}, {b}): {c}" for (a, b), c in sorted(tab.items(), key=lambda t: (t[0][0] or 0, t[0][1]))), flush=True)
