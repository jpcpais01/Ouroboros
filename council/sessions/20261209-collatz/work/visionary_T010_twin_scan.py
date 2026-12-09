# VISIONARY T010: scan every n (float64 FFT DP, validated against the 600-bit exact DP at 16 values of n)
# Envelope of R_F(n) = max_s |muhat_F(x^s)| over dyadic blocks n in [2^j, 2^{j+1}).
import numpy as np, sys, math
def RF(n):
    L = 1
    while L < n: L <<= 1
    r = np.arange(1, L + 1); w = np.zeros(L); np.add.at(w, r % L, 2.0 ** (-r) / (1 - 2.0 ** (-L)))
    Wf = np.fft.rfft(w); f = np.ones(L); e = np.arange(L)
    for k in range(n, 0, -1):
        sign = np.where(((n - k) & ~e) == 0, -1.0, 1.0)
        f = np.fft.irfft(np.fft.rfft(sign * f) * Wf, n=L)
    a = np.abs(f); s = int(np.argmax(a)); return a[s], s
nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 1024
print("block [2^j,2^{j+1}) :  max_n R_F(n) (at n)   min_n R_F(n) (at n)   ln(max)/ (log2 n)^2 at block start")
j = 0
while (1 << j) <= nmax:
    lo, hi = 1 << j, min(1 << (j + 1), nmax + 1)
    vals = [(RF(n)[0], n) for n in range(lo, hi)]
    mx = max(vals); mn = min(vals)
    print(f"j={j:2d}  max {mx[0]:.3e} (n={mx[1]})   min {mn[0]:.3e} (n={mn[1]})   {math.log(mx[0])/max(1,j)**2:.3f}")
    sys.stdout.flush(); j += 1
