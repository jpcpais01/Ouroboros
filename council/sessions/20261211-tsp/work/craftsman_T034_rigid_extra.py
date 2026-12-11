"""CRAFTSMAN T034: (a) the six cores with rho_inf = 4/3 and no good 1/3-matching law: value of the limit LP restricted to
tours that double no 1/2-edge (INTUITIONIST's rho_Z), exact;  (b) the dual of the necklace core r = 5 (which edges are charged).
"""
import json, gzip, glob
from fractions import Fraction as Fr
import numpy as np
from craftsman_T020_rhoinf import columns_core, certify_minmax
from craftsman_T034_necklace import necklace

seen = 0
for fn in sorted(glob.glob('craftsman_T034_match_*.jsonl.gz')):
    for line in gzip.open(fn, 'rt'):
        c = json.loads(line)
        if c['rho_inf'] == '4/3' and c['t'] not in (None, '1/3'):
            n = c['n']; half = [tuple(e) for e in c['half']]; one = [tuple(e) for e in c['one']]
            A, q = columns_core(n, half, one, 'inf'); nh = len(half)
            keep = A[:nh].max(axis=0) <= 2                      # row value 2*mult on 1/2-edges: mult <= 1
            LB, UB = certify_minmax(A[:, keep])[:2]
            LBa, UBa, mu, wF, sw = certify_minmax(A)
            used = A[:, mu > 1e-9]; dbl = int((used[:nh].max(axis=0) > 2).sum())
            seen += 1
            print(f"(a) {fn.split('match_')[1].split('.')[0]} n={n} M={one}: t={c['t']}  rho_inf={LBa if LBa == UBa else (LBa, UBa)}  "
                  f"rho_Z (no doubled 1/2-edge) = {LB if LB == UB else (LB, UB)}  [{int(keep.sum())}/{A.shape[1]} columns];"
                  f" an optimal law: {used.shape[1]} tours, {dbl} with a doubled 1/2-edge", flush=True)
print("(a) cores treated:", seen)
n, half, one = necklace(5, 0)
A, q = columns_core(n, half, one, 'inf'); LB, UB, mu, wF, sw = certify_minmax(A)
E = half + one
print("(b) necklace r=5: rho_inf", LB, UB, " dual weights:", [(E[i], str(w / sw)) for i, w in enumerate(wF) if w])
