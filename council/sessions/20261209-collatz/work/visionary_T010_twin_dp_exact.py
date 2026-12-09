# VISIONARY T010: high-precision (fixed point, P bits) backward DP for the twin Fourier coefficient
#   muhat_F(x^s) = E prod_{k=1}^n (-1)^{[(n-k) subset (s - S_k mod L)]}, all s in Z/L at once.
# Geometric kernel h(u) = sum_{r>=1} 2^{-r} g(u-r) (circular, exact) via h(u) = (g(u-1)+h(u-1))/2.
# float64 FFT version (visionary_T010_twin_fourier.py part 2) hits a 1e-16 noise floor; this one does not.
import sys
P = 600
ONE = 1 << P
def dp(n):
    L = 1
    while L < n: L <<= 1
    f = [ONE] * L
    for k in range(n, 0, -1):
        d = n - k
        g = [(-v if (d & ~e) == 0 else v) for e, v in enumerate(f)]
        # h(0) = (1/(1-2^-L)) sum_{r=1}^L 2^{-r} g(-r mod L)
        acc = 0
        for r in range(L, 0, -1):
            acc = (g[(-r) % L] + acc) // 2
        h0 = (acc * ONE) // (ONE - (ONE >> L))
        h = [0] * L; h[0] = h0
        for u in range(1, L):
            h[u] = (g[u - 1] + h[u - 1]) // 2
        f = h
    return L, f
if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or [16, 32, 64, 96, 128, 160, 192, 256, 320, 384, 448, 512]
    prev = None
    print(" n    R_F(n)=max_s|muhat(x^s)|   s*   n-s*   |muhat(x^{n-1})|   local rate(nat log/step)  rate from 0")
    import math
    for n in ns:
        L, f = dp(n)
        a = [abs(v) for v in f]; s = max(range(L), key=lambda i: a[i])
        R = a[s] / ONE; R1 = a[(n - 1) % L] / ONE
        lr = (math.log(prev[1]) - math.log(R)) / (n - prev[0]) if prev else float('nan')
        print(f"{n:4d}  {R:.6e}  {s:5d} {n-s:5d}   {R1:.6e}   {lr:.4f}   {-math.log(R)/n:.4f}")
        prev = (n, R); sys.stdout.flush()
