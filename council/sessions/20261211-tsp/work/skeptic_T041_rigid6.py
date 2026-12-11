# SKEPTIC T041: the six "rigid cores" of CRAFTSMAN T040, recomputed with my own code (instances read from his certificate
# files: only n, half, one are used).  For each: subtour check (all cuts), number of 3-chain cuts, t over good matchings,
# rho_PM, rho_Z (tours with no doubled half-edge).  Float LPs (HiGHS).  rho_inf >= 4/3 by the odd-cut lemma when a 3-chain cut
# exists, and rho_inf <= rho_Z, so rho_Z = 4/3 + a 3-chain cut  ==>  rho_inf = 4/3.
import gzip, json, glob, itertools
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from skeptic_T041_rigid import conn

def lp(cols, rhs):
    m = len(cols); r = len(rhs)
    A = np.zeros((r, m + 1))
    for j, c in enumerate(cols): A[:, j] = c
    A[:, m] = -np.array(rhs)
    res = linprog(c=[0] * m + [1], A_ub=A, b_ub=np.zeros(r), A_eq=[[1] * m + [0]], b_eq=[1], bounds=[(0, None)] * (m + 1), method="highs")
    return res.fun

seen = 0
for fn in sorted(glob.glob("craftsman_T034_match_*.jsonl.gz")):
    for line in gzip.open(fn, "rt"):
        c = json.loads(line)
        if c["t"] is None or Fr(c["rho_inf"]) != Fr(4, 3) or Fr(c["t"]) == Fr(1, 3): continue
        seen += 1
        n = c["n"]; half = [tuple(e) for e in c["half"]]; chains = [tuple(e) for e in c["one"]]
        E = half + chains; nh = len(half); x = [0.5] * nh + [1.0] * len(chains)
        mn = min(sum(x[i] for i, (a, b) in enumerate(E) if ((S >> a) & 1) != ((S >> b) & 1)) for S in range(1, 2 ** (n - 1)))
        k3 = sum(1 for S in range(1, 2 ** (n - 1)) if all(((S >> a) & 1) == ((S >> b) & 1) for a, b in half)
                 and sum(((S >> a) & 1) != ((S >> b) & 1) for a, b in chains) == 3)
        PM = []
        def rec(used, cur):
            v = next((u for u in range(n) if not (used >> u) & 1), None)
            if v is None: PM.append(tuple(cur)); return
            for i, (a, b) in enumerate(E):
                if v in (a, b):
                    w = b if a == v else a
                    if not (used >> w) & 1: rec(used | (1 << v) | (1 << w), cur + [i])
        rec(0, [])
        good = [N for N in PM if conn(n, [E[i] for i in range(len(E)) if not (i in N and i < nh)])]
        t = lp([[1 if i in N else 0 for i in range(len(E))] for N in good], [1] * len(E))
        rpm = lp([[(0 if i in N else 1) if i < nh else (2 if i in N else 1) for i in range(len(E))] for N in good], x)
        hv = [[i for i, e in enumerate(half) if v in e] for v in range(n)]
        colsZ = []
        for h in itertools.product((0, 1), repeat=nh):
            par = [(h[hv[v][0]] + h[hv[v][1]]) & 1 for v in range(n)]
            if any(par[a] != par[b] for a, b in chains): continue
            if not conn(n, [half[i] for i in range(nh) if h[i]] + chains): continue
            colsZ.append(list(h) + [1 if par[a] else 2 for a, b in chains])
        rz = lp(colsZ, x)
        print(f"{fn.split('match_')[1][:-9]:8s} n={n} M={chains}: min cut {mn}, 3-chain cuts {k3}, PMs {len(PM)}, good {len(good)}, "
              f"t={t:.6f} (file {c['t']}), rho_PM={rpm:.6f}, rho_Z={rz:.6f} ({len(colsZ)} tours)", flush=True)
print("rigid cores found in the files:", seen)
