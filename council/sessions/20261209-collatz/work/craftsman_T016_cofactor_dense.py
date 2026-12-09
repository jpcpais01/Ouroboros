"""CRAFTSMAN T016: C-006 drift test on a dense-ish grid to n=2000: ratio R_u(n)/R_1(n), u in {1,11,41,17}."""
import math, json, sys
from craftsman_T016_scan import scan
L2 = math.log2(3); res = {}
for n in list(range(100, 1001, 100)) + list(range(1200, 2001, 200)):
    res[n] = {}
    for u in [1, 11, 41, 17]:
        c = round(n*L2 - math.log2(u)); o = scan(n, u, list(range(c-22, c+4)))
        s = max(o, key=lambda v: abs(o[v])); res[n][u] = [abs(o[s]), s]
    print(n, f"R1={res[n][1][0]:.4e} s1={res[n][1][1]}", " ".join(f"u={u}:{res[n][u][0]/res[n][1][0]:.4f}" for u in [11, 41, 17]), flush=True)
    json.dump(res, open("craftsman_T016_cofactor_dense.json", "w"))
