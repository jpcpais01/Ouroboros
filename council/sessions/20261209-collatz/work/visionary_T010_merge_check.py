# VISIONARY T010: are coincident residuals of Delta explained by orbit merging, i.e. equal (k, T^m c)?
# R_c(y) = (1+x)^{-k} Psi(T^m c + 3^k y) + C_c (proven in T010), so equal (k, T^m c, C_c) => equal residual.
import numpy as np, sys
sys.path.insert(0, '.')
from visionary_T010_carry_residuals import count_residuals
for m in range(4, 19, 2):
    c = np.arange(1 << m, dtype=np.int64); n = c.copy(); k = np.zeros_like(c)
    for _ in range(m):
        odd = (n & 1) == 1
        n = np.where(odd, (3*n+1)//2, n//2); k += odd
    pairs = len(set(zip(k.tolist(), n.tolist())))
    rng = np.random.default_rng(7)
    ys = [0, 1, 2, 3] + [int(v) for v in rng.integers(0, 1 << 40, 28)]
    N = count_residuals(m, ys, 40, 1)
    print(f"m={m:2d} 2^m={1<<m:7d}  #(k,T^m c)={pairs:7d}  N(m,inf)>= {N:7d} (32 sample y)")
