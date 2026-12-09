"""CRAFTSMAN T016: fast float64 scan of R(n) = max_s |mu^_n(u 2^s)| over an s-window near n log2 3 (u odd, 3∤u).
mu^_n(xi) = E e(xi X_n/3^n),  X_n = sum_k 3^{k-1} 2^{-S_k}.  Phase at step k, S_k=t: (u 2^{s-t} mod 3^{n+1-k})/3^{n+1-k}.
Band truncation S_k in [Lo_k, Up_k] (20 sigma + 110 bits at the top). Vectorized over the s-window.
usage: python3 craftsman_T016_scan.py n0 n1 [u] [wlo whi] [out.json]   (window s in [round(nL)-whi, round(nL)-wlo])"""
import sys, math, json, time
import numpy as np
from scipy.signal import lfilter
L2 = math.log2(3)
def Up(k): return 2*k + int(20*math.sqrt(2*k)) + 110
def Lo(k): return max(k, 2*k - int(20*math.sqrt(2*k)) - 20)

def scan(n, u=1, svals=None):
    if svals is None:
        c = round(n*L2); svals = list(range(c-14, c+1))
    svals = np.array(svals); smin, smax = int(svals.min()), int(svals.max())
    N = 3**n; Umax = Up(n)
    dmin, dmax = smin - Umax, smax - 1
    inv2 = pow(2, -1, N)
    z = (u * (pow(2, dmin, N) if dmin >= 0 else pow(inv2, -dmin, N))) % N
    Z = []
    for d in range(dmin, dmax+1):
        Z.append(z); z = (2*z) % N
    P = None; prevlo = None
    for k in range(1, n+1):
        m = 3**(n+1-k); lo, up = Lo(k), Up(k)
        # d = s - t, t in [lo,up]  ->  d in [smin-up, smax-lo]
        a, b = smin - up - dmin, smax - lo - dmin
        row = np.array([(Z[i] % m)/m for i in range(a, b+1)])
        t = np.arange(lo, up+1)
        idx = (svals[:, None] - t[None, :]) - dmin - a
        ph = np.exp(2j*math.pi*row[idx])
        if k == 1:
            Q = np.broadcast_to(0.5**t, ph.shape).astype(complex)
        else:
            # Q(t) = sum_{a>=1} 2^{-a} P(t-a): P lives on [prevlo, prevup]
            Pfull = np.zeros((len(svals), up+1), dtype=complex)
            w = min(P.shape[1], up+1-prevlo)
            Pfull[:, prevlo:prevlo+w] = P[:, :w]
            Q = lfilter([0, 0.5], [1, -0.5], Pfull, axis=1)[:, lo:up+1]
        P = Q*ph; prevlo = lo
    return dict(zip(svals.tolist(), P.sum(axis=1).tolist()))

if __name__ == "__main__":
    n0, n1 = int(sys.argv[1]), int(sys.argv[2]); u = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    wlo, whi = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 14)
    out = sys.argv[6] if len(sys.argv) > 6 else None
    res = {}
    for n in range(n0, n1+1):
        t0 = time.time(); c = round(n*L2)
        o = scan(n, u, list(range(c-whi, c-wlo+1)))
        s = max(o, key=lambda v: abs(o[v]))
        res[n] = dict(s=s, R=abs(o[s]), off=n*L2-s, edge=(s in (c-whi, c-wlo)))
        print(f"n={n} s={s} off={n*L2-s:.2f} R={abs(o[s]):.6e} edge={res[n]['edge']} ({time.time()-t0:.1f}s)", flush=True)
        if out: json.dump(res, open(out, 'w'))
