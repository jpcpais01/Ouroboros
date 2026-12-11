# SKEPTIC T041: exact upper bound rho_inf <= 4/3 on the six rigid cores, by a rational law on tours that double no half-edge.
# (Lower bound: the 3-chain cut + odd-cut lemma.)  Own enumeration; LP float, then the law is rationalised and re-checked in Fractions.
import gzip, json, glob, itertools
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from skeptic_T041_rigid import conn
for fn in sorted(glob.glob("craftsman_T034_match_*.jsonl.gz")):
    for line in gzip.open(fn, "rt"):
        c = json.loads(line)
        if c["t"] is None or Fr(c["rho_inf"]) != Fr(4, 3) or Fr(c["t"]) == Fr(1, 3): continue
        n = c["n"]; half = [tuple(e) for e in c["half"]]; chains = [tuple(e) for e in c["one"]]; nh = len(half)
        x = [Fr(1, 2)] * nh + [Fr(1)] * len(chains)
        hv = [[i for i, e in enumerate(half) if v in e] for v in range(n)]
        cols = []
        for h in itertools.product((0, 1), repeat=nh):
            par = [(h[hv[v][0]] + h[hv[v][1]]) & 1 for v in range(n)]
            if any(par[a] != par[b] for a, b in chains): continue
            if not conn(n, [half[i] for i in range(nh) if h[i]] + chains): continue
            cols.append(list(h) + [1 if par[a] else 2 for a, b in chains])
        m = len(cols); r = len(x); A = np.zeros((r, m + 1))
        for j, col in enumerate(cols): A[:, j] = col
        A[:, m] = -np.array([float(v) for v in x])
        res = linprog(c=[0] * m + [1], A_ub=A, b_ub=np.zeros(r), A_eq=[[1] * m + [0]], b_eq=[1], bounds=[(0, None)] * (m + 1), method="highs-ds")
        best = None
        for D in (12, 24, 60, 120, 360, 2520):
            lam = [Fr(float(v)).limit_denominator(D) if v > 1e-9 else Fr(0) for v in res.x[:m]]; s = sum(lam); lam = [l / s for l in lam]
            val = max(sum(l * col[i] for l, col in zip(lam, cols) if l) / x[i] for i in range(r))
            if best is None or val < best[0]: best = (val, D, sum(1 for l in lam if l))
            if val == Fr(4, 3): break
        print(f"n={n} M={chains}: exact value of the rational law = {best[0]} (denominator bound {best[1]}, {best[2]} atoms, no doubled half-edge)")
