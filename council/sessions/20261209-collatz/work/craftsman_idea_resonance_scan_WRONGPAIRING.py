"""WARNING (CRAFTSMAN, same turn): this file computes sum_k 3^{n-k} 2^{-S_k}, the WRONG pairing; it is NOT Tao's Syracuse variable.
Kept only as a record of the error. The correct computation is craftsman_idea_syrac2.py.
CRAFTSMAN: the resonant frequencies xi = r*2^s mod 3^n.  R(n) := max_s |mu_n^(2^s)|  (and small r).
Uses the DP of craftsman_idea_resonance.py with a shared phase table g(j,d) = (2^d mod 3^j)/3^j."""
import numpy as np, sys
from math import pi

def scan(n, r=1, SMAX=None, srange=None):
    if SMAX is None: SMAX = 4*n + 80
    D = 2*SMAX + 1   # d = s - t in [-SMAX, SMAX] ... s up to SMAX
    if srange is None: srange = range(0, SMAX+1)
    # table: ph[j][d+SMAX] = (r*2^d mod 3^j)/3^j
    tabs = []
    for j in range(1, n+1):
        m = 3**j; inv = pow(2, -1, m)
        row = np.empty(D); y = (r * pow(inv, SMAX, m)) % m
        for k in range(D):
            row[k] = y / m; y = (2*y) % m
        tabs.append(row)
    t = np.arange(SMAX+1)
    base = np.where(t >= 1, 0.5**t, 0.0)
    out = {}
    for s in srange:
        idx = s - t + SMAX                       # d = s - t
        P = base * np.exp(2j*pi*tabs[0][idx])
        for j in range(2, n+1):
            # Q[t] = sum_{t'<t} P[t'] 2^{-(t-t')}  via recursion
            Q = np.empty_like(P); G = 0j; Q[0] = 0
            for k in range(1, SMAX+1):
                G = (G + P[k-1]) * 0.5; Q[k] = G
            P = Q * np.exp(2j*pi*tabs[j-1][idx])
        out[s] = abs(P.sum())
    return out

if __name__ == "__main__":
    for n in [int(x) for x in sys.argv[1:]]:
        o = scan(n)
        s_best = max(o, key=o.get)
        print(f"n={n:3d}  R(n)=max_s|mu^(2^s)|={o[s_best]:.6e} at s={s_best}  (s/n={s_best/n:.3f})", flush=True)
