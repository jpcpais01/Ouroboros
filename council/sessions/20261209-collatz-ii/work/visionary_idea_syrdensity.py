# VISIONARY idea round: level-n Haar density f_n of Tao's 3-adic Syracuse measure.
# f_n = P^n 1, (P f)(x) = 3 * sum_{a>=1, 2^a x = 1 mod 3} 2^{-a} f((2^a x - 1)/3 mod 3^{n-1}),
# i.e. f_n(x) = 3^n * Prob( X = sum_{k>=1} 3^{k-1} 2^{-S_k} == x mod 3^n ), S_k sums of iid Geom(1/2) (a>=1).
# Saves f_n for n<=NMAX in visionary_idea_fn_<n>.npy
import numpy as np, sys
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 13
A = 70
f = np.ones(1)
for n in range(1, NMAX + 1):
    M = 3**n; Mp = 3**(n-1)
    x = np.arange(M, dtype=np.int64)
    g = np.zeros(M)
    for a in range(1, A + 1):
        t = (pow(2, a, M) * x) % M
        ok = (t % 3) == 1
        y = ((t[ok] - 1) // 3) % Mp
        g[ok] += 3.0 * 2.0**(-a) * f[y]
    # report
    units1 = g[x % 3 == 1]; units2 = g[x % 3 == 2]
    lift = f[x % Mp] if n > 1 else np.ones(M)
    print(f"n={n:2d} mean={g.mean():.12f}  class1: min {units1.min():.4f} max {units1.max():.4f} | class2: min {units2.min():.4f} max {units2.max():.4f} | L2^2 {np.mean(g*g):.6f} | sup|f_n-f_(n-1)| {np.abs(g-lift).max():.4f}  mean|.| {np.abs(g-lift).mean():.5f}", flush=True)
    f = g
    np.save(f"visionary_idea_fn_{n}.npy", f)
