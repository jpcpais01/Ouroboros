"""CRAFTSMAN, LINE B (1): CERTIFIED lower bounds  M(n) >= |mu^_n(2^s)| >= L(n)  for 1 <= n <= NMAX.

Object.  X_n = sum_{k=1}^n 3^{k-1} 2^{-S_k}  (mod 3^n),  S_k = a_1+...+a_k,  a_i iid Geom(1/2) on {1,2,...}
(Tao's Syrac(Z/3^n), see T007).  mu^_n(xi) = E e(xi X_n / 3^n).  M(n) = max_{3 not| xi} |mu^_n(xi)|.
Since 3 does not divide 2^s, M(n) >= |mu^_n(2^s)| for EVERY s: one certified frequency gives a certified bound.

Exact DP.  With phi_k(t) = (2^{s-t} mod 3^{n+1-k}) / 3^{n+1-k}  (an exact rational),
   P_1(t) = 2^{-t} e(phi_1(t)),   P_k(t) = e(phi_k(t)) * sum_{a>=1} 2^{-a} P_{k-1}(t-a),   mu^ = sum_t P_n(t).
Truncation.  We only keep t <= U_k at step k.  The computed number is then EXACTLY
   E[ e(sum_k phi_k(S_k)) ; S_k <= U_k for all k ],
so |mu^ - computed| <= P(exists k: S_k > U_k) <= sum_k P(S_k > U_k), and P(S_k > U) = P(Bin(U,1/2) <= k-1),
which we evaluate EXACTLY in rational arithmetic (then round up).  (No lower truncation: S_k >= k always.)
Rounding.  All arithmetic in Arb ball arithmetic (python-flint), phases via arb.sin_cos_pi_fmpq on exact
rationals; the final ball radius is a rigorous bound on all rounding.  Certified value:
   L(n) = |computed|_lower - tail_bound.
Choice of s: a fast float64 DP scans s in [round(n log2 3)-12, round(n log2 3)-1] (all s < 2*3^{n-1} for n<=6)
and the argmax is certified.  The choice is heuristic; the certificate is not.
"""
import sys, math, time, json
import numpy as np
from fractions import Fraction
from scipy.signal import lfilter
from flint import arb, acb, fmpq, ctx

LOG23 = math.log2(3)

def U_of(k, n):
    # window top at step k; generous: mean 2k, sd sqrt(2k)
    return 2*k + int(16*math.sqrt(2*k)) + 60

def tail_bound(n):
    """exact upper bound (Fraction) for sum_{k<=n} P(S_k > U_k) = sum_k P(Bin(U_k,1/2) <= k-1)."""
    tot = Fraction(0)
    for k in range(1, n+1):
        U = U_of(k, n); c = 1; s = 0
        for j in range(0, k):            # sum_{j<k} C(U,j)
            s += c; c = c*(U-j)//(j+1)
        tot += Fraction(s, 2**U)
    return tot

def phases_int(n, s):
    """for each step k (1..n): list of (t, y, m) with phi_k(t) = y/m, t in [k, U_k]."""
    N = 3**n; inv2 = pow(2, -1, N); Umax = U_of(n, n)
    Y = [0]*(Umax+1); y = pow(2, s-1, N) if s >= 1 else pow(inv2, 1-s, N)
    for t in range(1, Umax+1):
        Y[t] = y; y = (y*inv2) % N
    return Y

def mu_float(n, s, Y=None):
    if Y is None: Y = phases_int(n, s)
    P = None
    for k in range(1, n+1):
        m = 3**(n+1-k); U = U_of(k, n)
        ph = np.array([(Y[t] % m)/m for t in range(k, U+1)])
        if k == 1:
            Q = 0.5**np.arange(1, U+1)
        else:
            # Q(t) = sum_{a>=1} 2^{-a} P(t-a),  t in [k,U];  P lives on [k-1, Uprev]
            Pfull = np.zeros(U+1, dtype=complex); Pfull[k-1:k-1+len(P)] = P
            Q = lfilter([0, 0.5], [1, -0.5], Pfull)[k:U+1]     # Q[t] = (Q[t-1] + P[t-1])/2
        P = Q*np.exp(2j*math.pi*ph)
    return complex(P.sum())

def mu_ball(n, s, prec=320, Y=None):
    ctx.prec = prec
    if Y is None: Y = phases_int(n, s)
    half = arb(fmpq(1, 2)); P = None; lo_prev = None
    for k in range(1, n+1):
        m = 3**(n+1-k); U = U_of(k, n)
        if k == 1:
            Q = []; w = arb(1)
            for t in range(1, U+1):
                w = w*half; Q.append(acb(w))
        else:
            Q = []; G = acb(0)
            for t in range(k, U+1):
                j = t-1-(k-1)                   # index of P_{k-1}(t-1)
                if 0 <= j < len(P): G = (G + P[j])*half
                else: G = G*half
                Q.append(G)
        newP = []
        for i, t in enumerate(range(k, U+1)):
            sn, cs = arb.sin_cos_pi_fmpq(fmpq(2*(Y[t] % m), m))
            newP.append(Q[i]*acb(cs, sn))
        P = newP
    tot = acb(0)
    for v in P: tot += v
    return tot

if __name__ == "__main__":
    n0, n1 = int(sys.argv[1]), int(sys.argv[2])
    out = sys.argv[3] if len(sys.argv) > 3 else None
    res = {}
    for n in range(n0, n1+1):
        t0 = time.time()
        c = round(n*LOG23)
        cand = range(0, 2*3**(n-1)) if n <= 6 else range(c-12, c)
        best = None
        for s in cand:
            Y = phases_int(n, s); v = abs(mu_float(n, s, Y))
            if best is None or v > best[0]: best = (v, s, Y)
        vf, s, Y = best
        z = mu_ball(n, s, Y=Y)
        a = abs(z)                                 # arb ball for |z|
        tb = tail_bound(n)
        tb_up = float(tb) * (1 + 1e-12) + 1e-300   # Fraction -> float, rounded up
        lower = a.lower() - arb(tb_up)             # rigorous lower bound (arb lower endpoint)
        L = float(lower.lower())
        res[n] = dict(s=s, float=vf, ball_mid=float(a.mid()), ball_rad=float(a.rad()), tail=tb_up, L=L,
                      ok=bool(L > 0))
        print(f"n={n:4d} s={s:5d} off={n*LOG23-s:5.2f} float={vf:.6e} ball={a.str(8)} tail<={tb_up:.1e}"
              f" L={L:.6e} ({time.time()-t0:.1f}s)", flush=True)
        if out:
            json.dump(res, open(out, "w"))
