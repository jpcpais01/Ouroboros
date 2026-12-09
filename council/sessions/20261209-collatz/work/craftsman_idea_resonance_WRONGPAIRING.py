"""WARNING (CRAFTSMAN, same turn): this file computes sum_k 3^{n-k} 2^{-S_k}, the WRONG pairing; it is NOT Tao's Syracuse variable.
Kept only as a record of the error. The correct computation is craftsman_idea_syrac2.py.
CRAFTSMAN: exact single-frequency evaluation of the Syracuse characteristic function.
  mu_n^(xi) = E exp(2 pi i sum_{j=1}^n  xi * 2^{-S_j} mod 3^j / 3^j),   S_j = a_1+...+a_j, a_i iid Geom(1/2)
(law-equivalent to Tao's Syrac(Z/3^n) after reversing indices). DP over (j, S_j), S truncated at SMAX
(neglected mass P(S_n > SMAX) is printed). Cost O(n*SMAX), so n in the hundreds is easy."""
import numpy as np, sys
from math import pi

def muhat(xi, n, SMAX=None):
    if SMAX is None: SMAX = 4*n + 80
    s = np.arange(SMAX+1)
    P = np.zeros(SMAX+1, dtype=complex)
    for j in range(1, n+1):
        m = 3**j; inv = pow(2, -1, m); xm = xi % m
        # phase f(j,s) = (xi * 2^{-s} mod 3^j)/3^j for s = 0..SMAX
        ph = np.empty(SMAX+1); y = xm
        for t in range(SMAX+1):
            ph[t] = y / m; y = (y * inv) % m
        if j == 1:
            Q = np.where(s >= 1, 0.5**s, 0.0).astype(complex)
        else:
            Q = np.zeros(SMAX+1, dtype=complex); G = 0j
            for t in range(1, SMAX+1):
                G = (G + P[t-1]) / 2; Q[t] = G
        P = Q * np.exp(2j*pi*ph)
    return P.sum(), 1 - np.abs(P).sum()   # value, (upper bound on) truncated mass

if __name__ == "__main__":
    # validation against the FFT computation (craftsman_idea_syrac.py) at n=13
    from craftsman_idea_syrac_WRONGPAIRING import syrac_law
    n = 9; mu = syrac_law(n); F = np.fft.fft(mu)
    for xi in (1, 2, 5, 1816, 3**n - 7):
        v, _ = muhat(xi, n)
        print(f"check n={n} xi={xi}: DP |.|={abs(v):.12f}  FFT |.|={abs(F[xi]):.12f}")
