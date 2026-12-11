"""CRAFTSMAN T027: is the hierarchical value root-independent because it equals the TWO-SIDED value?
rho_HH(x) := min rho such that rho x dominates a law on tours F with F[S] connected for EVERY x-tight set S (both sides
of every tight cut).  Compared with rho_H(x,u) (only the side away from u).  Exact (certify_minmax)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from math import gcd
from collections import Counter
import numpy as np
from craftsman_T027_htr import Inst, hier_value, tight_sets, connected_in
from craftsman_T020_rhoinf import certify_minmax
from craftsman_T016_rroot import read_chp
path, n = sys.argv[1], int(sys.argv[2]); cnt = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
J = Counter()
for i, (edges, x) in enumerate(read_chp(path, n)[:cnt]):
    I = Inst(f"#{i}", n, edges, x)
    hv = [hier_value(I, u) for u in range(n)]
    assert all(a == b for a, b in hv)
    ts = set()
    for u in range(n):
        ts |= set(tight_sets(n, edges, x, u))
    pres = I.O | I.D; keep = np.ones(len(pres), dtype=bool)
    for S in sorted(ts, key=lambda s: bin(s).count('1')):
        idx = np.nonzero(keep)[0]
        keep[idx[~connected_in(pres[idx], S, n, edges)]] = False
    A = I.A_all[keep]
    if len(A) == 0:
        hh = None
    else:
        L = 1
        for v in x:
            L = L * v.numerator // gcd(L, v.numerator)
        unit = np.array([int(L / v) for v in x], dtype=np.int64)
        LB, UB = certify_minmax(np.unique(A.astype(np.int64) * unit[None, :], axis=0).T)[:2]
        assert LB == UB; hh = UB / L
    J[(str(min(a for a, b in hv)), str(max(a for a, b in hv)), str(hh))] += 1
print(f"n={n}: (min_u rho_H, max_u rho_H, two-sided rho_HH): count")
for k, v in sorted(J.items()):
    print("   ", k, v)
