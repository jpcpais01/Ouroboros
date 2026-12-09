"""CRAFTSMAN, opening idea round, session 20261209-collatz.   (corrected version; see *_WRONGPAIRING.py)

Dynamics: N_m = (3 N_{m-1} + 1)/2^{a_m}  =>  N_n = 3^n 2^{-S_n} N_0 + sum_{m=1}^n 3^{n-m} 2^{-a_[m,n]},
so N_n mod 3^n = sum_{m=1}^n 3^{n-m} 2^{-(a_m+...+a_n)}.  With a_i iid Geom(1/2) this is Tao's Syrac(Z/3^n);
reversing the iid indices, Syrac(Z/3^n) =_d sum_{k=1}^n 3^{k-1} 2^{-S_k}  (S_k = a_1+...+a_k), the reduction of
Syrac(Z_3) = sum_{k>=1} 3^{k-1} 2^{-S_k}.
Exact law on Z/3^n by Horner: X = 2^{-b_1}(1 + 3*2^{-b_2}(1 + 3*2^{-b_3}( ... (1 + 3*2^{-b_n})))).
Fourier: M(n) = max_{3 not| xi} |E e(xi X/3^n)|.
Single-frequency DP: E e(xi X/3^n) = E exp(2 pi i sum_k (xi 2^{-S_k} mod 3^{n+1-k}) / 3^{n+1-k}).
"""
import numpy as np, sys
from math import pi

def layers(n):
    N = 3**n; out = []
    for v in range(n):
        L = 2*3**(n-v-1)
        pw = np.empty(L, dtype=np.int64); pw[0] = 1; k = 1
        while k < L:
            m = min(k, L-k); pw[k:k+m] = (pw[:m] * pow(2, k, N)) % N; k += m
        out.append((pw * (3**v)) % N)
    return out

def mult_geom(mu, lay):
    """law of x*2^{-b}, b ~ Geom(1/2) on {1,2,...}"""
    nu = np.zeros_like(mu); nu[0] = mu[0]
    for idx in lay:
        L = len(idx); f = mu[idx]
        ker = np.zeros(L); b = np.arange(1, L+1)
        np.add.at(ker, b % L, 2.0**(-b) / (1 - 2.0**(-L)))
        nu[idx] = np.fft.ifft(np.fft.fft(f) * np.conj(np.fft.fft(ker))).real
    return nu

def syrac_law(n):
    N = 3**n; lay = layers(n); x = np.arange(N)
    mu = np.zeros(N); mu[1] = 1.0
    mu = mult_geom(mu, lay)                          # W_n = 2^{-b_n}
    for _ in range(n-1):
        mu = np.bincount((3*x) % N, weights=mu, minlength=N)   # 3W
        mu = np.roll(mu, 1)                                     # 1 + 3W
        mu = mult_geom(mu, lay)                                 # 2^{-b}(1+3W)
    return mu

def muhat(xi, n, SMAX=None):
    if SMAX is None: SMAX = 4*n + 80
    s = np.arange(SMAX+1); P = None
    for k in range(1, n+1):
        m = 3**(n+1-k); inv = pow(2, -1, m); y = xi % m
        ph = np.empty(SMAX+1)
        for t in range(SMAX+1): ph[t] = y / m; y = (y*inv) % m
        if k == 1: Q = np.where(s >= 1, 0.5**s, 0.0).astype(complex)
        else:
            Q = np.zeros(SMAX+1, dtype=complex); G = 0j
            for t in range(1, SMAX+1): G = (G + P[t-1]) / 2; Q[t] = G
        P = Q * np.exp(2j*pi*ph)
    return P.sum()

def mc_dynamical(n, T=300000, seed=2):
    """sample a_i iid Geom and evaluate the DYNAMICAL formula sum_m 3^{n-m} 2^{-a_[m,n]} mod 3^n"""
    rng = np.random.default_rng(seed); N = 3**n; inv2 = pow(2, -1, N)
    a = rng.geometric(0.5, size=(T, n)); X = np.zeros(T, dtype=np.int64)
    for m in range(1, n+1):
        e = a[:, m-1:].sum(axis=1)
        X = (X + 3**(n-m) * np.array([pow(inv2, int(t), N) for t in e])) % N
    return np.bincount(X, minlength=N)/T

def true_orbits(n, T=200000, seed=3):
    """genuine Syracuse orbits of random odd N_0 < 2^200: law of N_n mod 3^n"""
    import random; random.seed(seed); N = 3**n; out = np.zeros(N)
    for _ in range(T):
        x = random.getrandbits(200) | 1
        for _ in range(n):
            x = 3*x+1
            x >>= (x & -x).bit_length()-1
        out[x % N] += 1
    return out/T

if __name__ == "__main__":
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 13
    for n in (2, 3, 4):
        e = syrac_law(n)
        print(f"check n={n}: max|exact - MC(dyn. formula)|={np.abs(e-mc_dynamical(n)).max():.1e}"
              f"  max|exact - true orbits|={np.abs(e-true_orbits(n)).max():.1e}")
    for n in (6, 9):
        mu = syrac_law(n); F = np.fft.fft(mu)
        # projection consistency: law mod 3^{n-1} must equal syrac_law(n-1)
        proj = np.bincount(np.arange(3**n) % 3**(n-1), weights=mu)
        print(f"check n={n}: projection err={np.abs(proj-syrac_law(n-1)).max():.1e}; "
              f"DP vs FFT at xi=1,5,2^20: " + " ".join(f"{abs(muhat(x,n)-np.conj(F[x%3**n])):.1e}" for x in (1,5,2**20)))
    prev = None
    print(" n   M(n)       ratio    argmax xi          xi = r*2^s mod 3^n (smallest |r|)   TV(mu,unif)")
    for n in range(1, NMAX+1):
        mu = syrac_law(n); N = 3**n
        F = np.abs(np.fft.fft(mu)); xi = np.arange(N); F[xi % 3 == 0] = 0
        k = int(F.argmax()); M = F[k]
        inv = pow(2, -1, N); y = k; best = None
        for s in range(2*3**(n-1)):
            r = y if y <= N//2 else y-N
            if best is None or abs(r) < abs(best[0]): best = (r, s)
            y = y*inv % N
        tv = 0.5*np.abs(mu-1/N).sum()
        print(f"{n:2d}  {M:.3e}  {'' if prev is None else f'{M/prev:.3f}':>6}  {k:9d}   r={best[0]:6d} s={best[1]:6d}   {tv:.4f}", flush=True)
        prev = M
