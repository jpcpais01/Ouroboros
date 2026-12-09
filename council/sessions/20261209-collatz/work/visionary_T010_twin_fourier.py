# VISIONARY T010: Tao's Syracuse Fourier problem in the characteristic-2 twin (2 -> x, 3 -> t = 1+x).
#
# Twin Syracuse variable: X_n = sum_{k=1}^n t^{k-1} x^{-S_k}  in  A_n = F_2[t]/(t^n),  S_k = a_1+..+a_k, a_i iid Geom(1/2).
# Additive character psi(a) = (-1)^{coef of t^{n-1} in a}.   M_F(n) = max_{xi unit} |E psi(xi X_n)|.
# Horner: X_n = x^{-a}(1 + t X'_{n-1}); x has order L = 2^ceil(log2 n) in A_n^*, so the a-sum is EXACT:
#   P(a = r mod L) = 2^{-r}/(1-2^{-L}), r = 1..L.
# Lucas: coef of t^d in x^e = (1+t)^e  is  binom(e,d) mod 2 = [d & ~e == 0]  (e taken mod L >= n).
# Hence for xi = x^s:   E psi(x^s X_n) = E prod_{k=1}^n (-1)^{[ (n-k) subset_of (s - S_k mod L) ]}   (binary digits).
# Part 1: exhaustive law on A_n (2^n states) + Walsh-Hadamard, n <= 20: M_F(n) and its argmax.
# Part 2: backward DP over U = s - S_k mod L, all s at once, n up to 4096: R_F(n) = max_s |muhat(x^s)|.
import numpy as np, sys

def inv_x_perm(j):
    """index map a -> x^{-1} a in A_j (t-basis bits); x^{-1} = 1+t+t^2+... so this is prefix-xor."""
    a = np.arange(1 << j, dtype=np.int64); h = a.copy(); s = 1
    while s < j:
        h ^= (h << s); s <<= 1
    return h & ((1 << j) - 1)

def twin_law(n):
    mu = np.array([0.0, 1.0])            # A_1: Y_1 = x^{-a} * 1 = 1
    for j in range(1, n + 1):
        if j > 1:                        # Y_j = x^{-a} (1 + t Y_{j-1})
            nu = np.zeros(1 << j)
            idx = (np.arange(1 << (j - 1)) << 1) | 1
            nu[idx] = mu; mu = nu
        L = 1
        while L < j: L <<= 1
        perm = inv_x_perm(j)
        out = np.zeros_like(mu); cur = mu.copy()
        for r in range(1, L + 1):
            nxt = np.zeros_like(cur); np.add.at(nxt, perm, cur) if False else None
            nxt[perm] = cur              # perm is a bijection: law of x^{-1} Z
            cur = nxt
            out += cur * (2.0 ** (-r) / (1 - 2.0 ** (-L)))
        mu = out
    return mu

def wht(v):
    v = v.copy(); h = 1; N = len(v)
    while h < N:
        v = v.reshape(-1, 2 * h); a = v[:, :h].copy(); b = v[:, h:].copy()
        v[:, :h] = a + b; v[:, h:] = a - b; v = v.reshape(N); h *= 2
    return v

def rev(i, n):
    return int(format(i, f'0{n}b')[::-1], 2)

def xpow_table(n):
    """dict: index of x^s in A_n -> s, for s in [0,L)"""
    L = 1
    while L < n: L <<= 1
    d = {}; cur = 1
    for s in range(L):
        d.setdefault(cur, s); cur = (cur ^ (cur << 1)) & ((1 << n) - 1)   # multiply by x = 1+t
    return d

def part1(nmax):
    print("n  M_F(n)      argmax xi = x^s ?   #xi attaining max   RMS*2^{n/2}")
    for n in range(1, nmax + 1):
        mu = twin_law(n)
        W = wht(mu)                       # W[eta] = sum mu(a)(-1)^{<eta,a>}
        # xi <-> eta = rev(xi); unit xi <=> xi bit0 = 1 <=> eta bit (n-1) = 1
        upper = np.abs(W[1 << (n - 1):]) if n > 1 else np.abs(W[1:])
        Mx = upper.max()
        etas = np.nonzero(np.abs(upper - Mx) < 1e-12)[0] + (1 << (n - 1) if n > 1 else 1)
        xis = [rev(int(e), n) for e in etas]
        tab = xpow_table(n)
        ss = sorted(tab[x] for x in xis if x in tab)
        rms = np.sqrt(np.mean(upper ** 2)) * 2 ** (n / 2)
        print(f"{n:2d} {Mx:.6e}  {len(ss)}/{len(xis)} are powers of x, s in {ss[:6]}   rms {rms:.3f}")
        sys.stdout.flush()

def part2(ns):
    print("\nDP at xi = x^s, all s:   n   R_F(n)   s*   n - s*   local rate (per step, natural log)")
    prev = None
    for n in ns:
        L = 1
        while L < n: L <<= 1
        r = np.arange(1, L + 1); w = np.zeros(L); np.add.at(w, r % L, 2.0 ** (-r) / (1 - 2.0 ** (-L)))
        Wf = np.fft.rfft(w)
        f = np.ones(L)                    # f_k(u), u = s - S_k mod L
        e = np.arange(L)
        for k in range(n, 0, -1):
            d = n - k
            sign = np.where((d & ~e) == 0, -1.0, 1.0)
            g = sign * f                  # g(v) = sign_k(v) f_k(v), v = U_k
            # f_{k-1}(u) = sum_r w_r g(u - r)  : circular convolution
            f = np.fft.irfft(np.fft.rfft(g) * Wf, n=L)
        a = np.abs(f); s = int(np.argmax(a)); R = a[s]
        rate = (np.log(prev[1]) - np.log(R)) / (n - prev[0]) if prev else float('nan')
        print(f"{n:5d}  {R:.4e}  s*={s:5d}  n-s*={n - s:5d}  {rate:.4f}")
        prev = (n, R); sys.stdout.flush()

if __name__ == "__main__":
    part1(int(sys.argv[1]) if len(sys.argv) > 1 else 18)
    part2([8, 16, 32, 48, 64, 96, 128, 192, 256, 320, 384, 448, 512, 640, 768, 896, 1024])
