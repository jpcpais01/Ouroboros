"""CRAFTSMAN T016: test C-006 (C-I4): R_u(n) = max over s with log2(u 2^s) in [nL-22, nL+3] of |mu^_n(u 2^s)|.
Is R_u(n)/R_1(n) -> c(u) (same rate), or does the rate depend on u?"""
import sys, math, json
import numpy as np
from craftsman_T016_scan import scan
L2 = math.log2(3)
us = [1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 37, 41, 43, 47, 49, 53, 85, 127, 129, 255, 257, 511, 1025, 4097]
ns = [int(x) for x in sys.argv[1:]] or [50, 100, 200, 300, 400, 500, 600, 800]
res = {}
for n in ns:
    res[n] = {}
    for u in us:
        c = round(n*L2 - math.log2(u)); o = scan(n, u, list(range(c-22, c+4)))
        s = max(o, key=lambda v: abs(o[v])); res[n][u] = (abs(o[s]), n*L2 - s - math.log2(u))
    print(f"n={n}: R_1={res[n][1][0]:.4e}  " + " ".join(f"{u}:{res[n][u][0]/res[n][1][0]:.3f}" for u in us[1:]), flush=True)
json.dump({n: {u: v for u, v in d.items()} for n, d in res.items()}, open("craftsman_T016_cofactor.json", "w"))
print("\nlocal rate per u (fit log R_u = a - b log n - c n over the n grid) and offset of argmax (bits):")
nn = np.array(ns, float)
for u in us:
    y = np.log([res[n][u][0] for n in ns]); X = np.vstack([np.ones_like(nn), -np.log(nn), -nn]).T
    co, *_ = np.linalg.lstsq(X, y, rcond=None)
    r_hi = (math.log(res[ns[-2]][u][0]) - math.log(res[ns[-1]][u][0]))/(ns[-1]-ns[-2])
    print(f"u={u:5d}  c_fit={co[2]:.5f} beta={co[1]:.2f}  last-interval rate={r_hi:.5f}  "
          f"ratio first/last={res[ns[0]][u][0]/res[ns[0]][1][0]:.3f}/{res[ns[-1]][u][0]/res[ns[-1]][1][0]:.3f}  offsets={[round(res[n][u][1],1) for n in ns]}")
