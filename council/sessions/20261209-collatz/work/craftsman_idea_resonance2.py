"""CRAFTSMAN: R(n) := max_s |E e(2^s Syrac(Z/3^n)/3^n)|  (the resonant frequencies xi = 2^s), exact DP.
phase at step k with S_k = t:  (2^{s-t} mod 3^{n+1-k}) / 3^{n+1-k}.  Table g[m][d] = (r 2^d mod 3^m)/3^m."""
import numpy as np, sys
from math import pi

def scan(n, r=1, SMAX=None, srange=None):
    if SMAX is None: SMAX = 4*n + 80
    D = 2*SMAX + 1
    if srange is None: srange = range(0, int(1.8*n) + 12)
    tab = {}
    for m in range(1, n+1):
        M = 3**m; inv = pow(2, -1, M); y = (r * pow(inv, SMAX, M)) % M
        row = np.empty(D)
        for k in range(D): row[k] = y / M; y = (2*y) % M
        tab[m] = row
    t = np.arange(SMAX+1); base = np.where(t >= 1, 0.5**t, 0.0)
    out = {}
    for s in srange:
        idx = s - t + SMAX
        P = base * np.exp(2j*pi*tab[n][idx])
        for k in range(2, n+1):
            Q = np.empty_like(P); G = 0j; Q[0] = 0
            for q in range(1, SMAX+1): G = (G + P[q-1]) * 0.5; Q[q] = G
            P = Q * np.exp(2j*pi*tab[n+1-k][idx])
        out[s] = P.sum()
    return out

if __name__ == "__main__":
    import math
    print("  n      R(n)        s*   s*/n   n*log2(3)-s*   phase of mu^ at s*")
    for n in [int(x) for x in sys.argv[1:]]:
        o = scan(n); s = max(o, key=lambda u: abs(o[u]))
        print(f"{n:4d}  {abs(o[s]):.4e}  {s:4d}  {s/n:.3f}  {n*math.log2(3)-s:7.2f}   {np.angle(o[s])/(2*pi):+.3f}", flush=True)
