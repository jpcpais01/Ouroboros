# VISIONARY, T010 breakout (LINE C): residual complexity of the carry map Delta = Psi o delta^{-1}.
#
# delta: Z_2 -> F_2[[x]] is the digit map (sum b_i 2^i -> sum b_i x^i).
# Psi_eps = Q_F^{-1} o Q_eps, where Q_eps is the parity-vector map of T_eps(n) = n/2 or (3n+eps)/2, eps = +1 or -1.
# Delta_eps is 1-Lipschitz (causal) on bit streams.  Its residual at a length-m prefix c in [0,2^m) is
#     R_c(y) = coefficients m .. m+r-1 of Psi_eps(c + 2^m y),   y in Z/2^r.
# N(m,r) = #distinct functions R_c (c ranges over 2^m prefixes) restricted to y in Z/2^r, output mod x^r.
# Delta finite-state  <=>  sup_m N(m,infinity) < infinity.
#
# Usage: python3 visionary_T010_carry_residuals.py        (prints both tables)
import numpy as np, sys

MASK64 = np.uint64(0xFFFFFFFFFFFFFFFF)

def prefix_xor(h, M):
    """multiply by 1/(1+x) mod x^M (cumulative xor), vectorized on uint64"""
    s = 1
    while s < M:
        h = h ^ (h << np.uint64(s)); s <<= 1
    return h & np.uint64((1 << M) - 1) if M < 64 else h

def psi_mod(n, M, eps):
    """Psi_eps(n) mod x^M for an array n (uint64, interpreted mod 2^64), M <= 63."""
    n = n.astype(np.uint64).copy()
    acc = np.zeros_like(n)
    P = prefix_xor(np.ones_like(n), M)          # (1+x)^{-1} mod x^M
    e = np.uint64(1) if eps == 1 else np.uint64(0xFFFFFFFFFFFFFFFF)
    for j in range(M):
        odd = (n & np.uint64(1)).astype(bool)
        acc = np.where(odd, acc ^ ((P << np.uint64(j)) & np.uint64((1 << M) - 1)), acc)
        P = np.where(odd, prefix_xor(P, M), P)
        n = np.where(odd, (np.uint64(3) * n + e) >> np.uint64(1), n >> np.uint64(1))
    return acc

def count_residuals(m, ys, r, eps):
    c = np.arange(1 << m, dtype=np.uint64)
    cols = []
    for y in ys:
        v = psi_mod(c + (np.uint64(y) << np.uint64(m)), m + r, eps)
        cols.append(v >> np.uint64(m))
    T = np.stack(cols, axis=1)
    return len(np.unique(T, axis=0))

if __name__ == "__main__":
    # sanity: Psi_+(1) = 1/(1+x+x^2) = 1+x+x^3+x^4+x^6+... ; Psi_-(n) = Psi_+(-n)
    M = 24
    a = psi_mod(np.array([1], dtype=np.uint64), M, 1)[0]
    print("Psi+(1) mod x^24:", format(int(a), '024b')[::-1])
    ns = np.arange(1, 5000, dtype=np.uint64)
    neg = (np.uint64(0) - ns)
    print("Psi-(n) == Psi+(-n) for n<5000 mod x^60:",
          bool(np.all(psi_mod(ns, 60, -1) == psi_mod(neg, 60, 1))))
    print("\nExact N(m,r) (all y in Z/2^r):   eps=+1 | eps=-1")
    for r in (1, 2, 3, 4, 6):
        rowp, rowm = [], []
        for m in range(1, 21):
            if m + r > 24: break
            ys = range(1 << r)
            rowp.append(count_residuals(m, ys, r, 1)); rowm.append(count_residuals(m, ys, r, -1))
        print(f"r={r}: +1 {rowp}\n     -1 {rowm}")
    print("\nLower bound for N(m,inf): r=40, 12 sample points y; compare 2^m")
    rng = np.random.default_rng(1)
    ys = [0, 1, 2, 3] + [int(v) for v in rng.integers(0, 1 << 40, 8)]
    for m in range(1, 21):
        p = count_residuals(m, ys, 40, 1); q = count_residuals(m, ys, 40, -1)
        print(f"m={m:2d}  2^m={1<<m:8d}  N+>={p:8d}  N->={q:8d}")
        sys.stdout.flush()
