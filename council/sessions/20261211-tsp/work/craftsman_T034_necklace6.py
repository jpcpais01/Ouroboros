"""CRAFTSMAN T034: necklace core with r squares, exact rho_inf by column generation over the FULL column list
(craftsman_T020_rhoinf.columns_core), for sizes where the dense LP is too big (r = 6: n = 24).
Final certificate: rational law on the generated columns -> exact UB; rational row weights -> exact LB = min over ALL columns
(int64 arithmetic).   Usage: python3 craftsman_T034_necklace6.py r twist
"""
import sys, time
from fractions import Fraction as Fr
from math import gcd
import numpy as np
from scipy.optimize import linprog
from craftsman_T020_rhoinf import columns_core
from craftsman_T034_necklace import necklace

r, twist = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time()
n, half, one = necklace(r, twist)
A, q = columns_core(n, half, one, 'inf'); assert q == 1
A = np.ascontiguousarray(A.astype(np.int16)); R, K = A.shape
print(f"r={r} twist={twist}: n={n}, {K} columns [{time.time()-t0:.0f}s]", flush=True)
Af = A.astype(np.float32)
w = np.ones(R) / R; sel = set()
for it in range(300):
    sc = w.astype(np.float32) @ Af
    new = [int(j) for j in np.argsort(sc)[:60] if int(j) not in sel]
    sel.update(new); cols = sorted(sel); B = A[:, cols].astype(float); k = len(cols)
    res = linprog(np.r_[np.zeros(k), 1.0], A_ub=np.hstack([B, -np.ones((R, 1))]), b_ub=np.zeros(R),
                  A_eq=np.r_[np.ones(k), 0.0][None, :], b_eq=[1.0], bounds=[(0, None)] * k + [(None, None)], method='highs-ds')
    rho = res.fun; w = np.clip(-res.ineqlin.marginals, 0, None)
    if float((w @ A.astype(np.float64)).min()) >= rho - 1e-9:
        break
lam = np.clip(res.x[:k], 0, None); best = None; A64 = A.astype(np.int64)
for d in (60, 1000, 10**5, 10**7):
    lf = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in lam]; s = sum(lf); lf = [f / s for f in lf]
    UB = max(sum(int(A64[i, cols[j]]) * lf[j] for j in range(k) if lf[j]) for i in range(R))
    wf = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in w]; sw = sum(wf); wf = [f / sw for f in wf]
    L = 1
    for f in wf:
        L = L * f.denominator // gcd(L, f.denominator)
    wi = np.array([int(f * L) for f in wf], dtype=np.int64)
    LB = Fr(int((wi @ A64).min()), L)
    if best is None or UB - LB < best[1] - best[0]:
        best = (LB, UB, lf, wf)
    if LB == UB:
        break
LB, UB, lf, wf = best; law = 1 + 1 / (3 + Fr(2, r - 2))
print(f"   rho_inf in [{LB}, {UB}] {'CERTIFIED' if LB == UB else 'not certified'};  hoped 1+1/(3+2/(r-2)) = {law}: "
      f"{'MATCH' if LB == UB == law else 'NO MATCH'}   ({it + 1} CG rounds, {k} columns in the LP, {sum(1 for f in lf if f)} atoms)  [{time.time()-t0:.0f}s]")
print(f"   dual weights on 1/2-edges: {sorted(set(map(str, wf[:len(half)])))}; on 1-edges: {sorted(set(map(str, wf[len(half):])))}", flush=True)
