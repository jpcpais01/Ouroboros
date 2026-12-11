"""SKEPTIC T027: independent rho_infinity on the CHP vertex lists n = 8, 9 (all vertices, D = all 1-edges).
Full enumeration of all tours with multiplicities {0,1,2} on supp(x) (no dominance), float HiGHS.
Compare with craftsman_T020_rhoinf_chp8-10.out histograms.   Usage: python3 -I skeptic_T027_chp.py FILE n"""
import sys, os, re, itertools
from fractions import Fraction as Fr
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from skeptic_T020_audit import lp_min_t
from skeptic_T020_coreR import all_tours2

path, n = sys.argv[1], int(sys.argv[2])
E = list(itertools.combinations(range(n), 2)); tok = re.compile(r'^\d{1,3}/\d{1,3}$')
hist = Counter(); worst = 0
with open(path) as fh:
    for line in fh:
        parts = line.split()
        if len(parts) != len(E) or not all(tok.match(p) for p in parts):
            continue
        vals = [Fr(int(p.split('/')[0]), int(p.split('/')[1])) for p in parts]
        edges = [e for e, v in zip(E, vals) if v > 0]; x = [v for v in vals if v > 0]
        T = np.array(all_tours2(n, edges), dtype=np.int64)
        A = T.T.astype(float)
        for k, v in enumerate(x):
            if v == 1:
                A[k] = A[k] + 2 * (A[k] == 0)
        A = np.unique(A, axis=1)
        r = lp_min_t(A, [float(v) for v in x])
        fr = Fr(r).limit_denominator(60)
        assert abs(float(fr) - r) < 1e-7, r
        hist[fr] += 1; worst = max(worst, r)
print(f"n={n}: {sum(hist.values())} vertices; max rho_inf = {worst:.9f}; histogram:",
      ", ".join(f"{k}: {v}" for k, v in sorted(hist.items())))
