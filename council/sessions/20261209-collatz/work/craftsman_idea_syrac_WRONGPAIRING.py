"""WARNING (CRAFTSMAN, same turn): this file computes sum_k 3^{n-k} 2^{-S_k}, the WRONG pairing; it is NOT Tao's Syracuse variable.
Kept only as a record of the error. The correct computation is craftsman_idea_syrac2.py.
CRAFTSMAN, opening idea round, session 20261209-collatz.

Exact law of Tao's Syracuse random variable
    Syrac(Z/3^n) = sum_{m=1}^n 3^{m-1} 2^{-(a_m+...+a_n)}  mod 3^n,   a_i iid Geom(1/2) on {1,2,...}
and its Fourier coefficients  mu_n^(xi) = E e(-xi*X/3^n).
Tao (2019, Prop. 1.17): max_{3 not| xi} |mu_n^(xi)| << n^{-A} for every A.
We compute M(n) := max_{3 not| xi} |mu_n^(xi)| exactly (double precision) for n <= NMAX.

Method: Horner form (law-equivalent after reversing the iid indices)
    X = 2^{-b_1}(3^{n-1} + 2^{-b_2}(3^{n-2} + ... + 2^{-b_n}*1)).
Multiplication by 2^{-b}, b~Geom(1/2): on each layer {3^v 2^i}, (2 is a primitive root mod 3^k)
it is cyclic correlation with the kernel 2^{-b}/(1-2^{-L}), done by FFT.
"""
import numpy as np, sys

def layers(n):
    N = 3**n
    out = []
    for v in range(n):
        L = 2*3**(n-v-1)          # phi(3^{n-v})
        idx = np.empty(L, dtype=np.int64)
        x = 3**v % N
        # powers of 2 times 3^v mod 3^n  (vectorised by doubling blocks)
        pw = np.empty(L, dtype=np.int64); pw[0] = 1
        k = 1
        while k < L:
            m = min(k, L-k)
            pw[k:k+m] = (pw[:m] * pow(2, k, N)) % N
            k += m
        idx = (pw * (3**v)) % N
        out.append(idx)
    return out

def mult_geom(mu, lay):
    nu = np.zeros_like(mu)
    nu[0] = mu[0]
    for idx in lay:
        L = len(idx)
        f = mu[idx]                               # f[i] = mu(3^v 2^i)
        ker = np.zeros(L); b = np.arange(1, L+1)
        ker[b % L] = 2.0**(-b) / (1 - 2.0**(-L))  # weight for shift b
        # nu[i] = sum_b ker[b] f[i+b]  (correlation)
        g = np.fft.ifft(np.fft.fft(f) * np.conj(np.fft.fft(ker))).real
        nu[idx] = g
    return nu

def syrac_law(n):
    N = 3**n
    lay = layers(n)
    mu = np.zeros(N); mu[1] = 1.0
    mu = mult_geom(mu, lay)
    for j in range(n-1, 0, -1):
        mu = np.roll(mu, 3**(n-j))                # add 3^{n-j}
        mu = mult_geom(mu, lay)
    return mu

def brute(n, trials=400000, seed=1):
    rng = np.random.default_rng(seed); N = 3**n
    inv2 = pow(2, -1, N)
    a = rng.geometric(0.5, size=(trials, n))
    X = np.zeros(trials, dtype=np.int64)
    for m in range(1, n+1):
        s = a[:, m-1:].sum(axis=1)
        X = (X + 3**(m-1) * np.array([pow(inv2, int(t), N) for t in s])) % N
    return np.bincount(X, minlength=N) / trials

if __name__ == "__main__":
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 13
    # sanity check against Monte Carlo
    for n in (2, 3, 4):
        e, b = syrac_law(n), brute(n)
        print(f"check n={n}: sum={e.sum():.12f}  max|exact-MC|={np.abs(e-b).max():.2e}")
    prev = None
    print(" n   M(n)=max_{3∤xi}|mu^|    ratio   argmax xi   xi/3^n      #xi within 1% of max")
    for n in range(1, NMAX+1):
        mu = syrac_law(n); N = 3**n
        F = np.abs(np.fft.fft(mu))
        xi = np.arange(N); F[xi % 3 == 0] = 0
        k = int(F.argmax()); M = F[k]
        # also consistency: law mod 3^{n-1} should equal syrac_law(n-1)
        print(f"{n:2d}  {M:.10f}  {'' if prev is None else f'{M/prev:.5f}':>8}  {k:9d}  {k/N:.6f}  {(F>0.99*M).sum()}")
        prev = M
        np.save(f"/tmp/syrac_F_{n}.npy", F.astype(np.float32))
