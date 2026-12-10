# VISIONARY T017: checks for "g not in L^2" (exact level identity + Fatou lower bound).
# f_n = level-n density of Tao's Syrac(Z_3) measure (arrays from visionary_idea_syrdensity.py).
# Identity: ||f_n||^2 - ||f_{n-1}||^2 = Cross_n >= (3/8) <f_{n-1}, f_{n-1} o A>,  A(y)=4y+1.
# Also: Cross_n computed directly from the recursion (pairs a != b of equal parity), a <= AMAX.
import numpy as np
AMAX = 60
prev = None
for n in range(1, 16):
    f = np.load(f"visionary_idea_fn_{n}.npy"); M = 3**n
    L2 = np.mean(f*f)
    y = np.arange(M, dtype=np.int64)
    J = np.mean(f * f[(4*y+1) % M])
    if prev is not None:
        Mp = 3**(n-1); x = np.arange(M, dtype=np.int64)
        # direct cross term: (sum_a u_a)^2 - sum_a u_a^2, u_a = 3 2^-a f_{n-1}(psi_a x)
        S = np.zeros(M); S2 = np.zeros(M)
        for a in range(1, AMAX+1):
            t = (pow(2, a, M) * x) % M; ok = (t % 3) == 1
            u = np.zeros(M); u[ok] = 3.0 * 2.0**(-a) * prev[((t[ok]-1)//3) % Mp]
            S += u; S2 += u*u
        cross = np.mean(S*S - S2); diag = np.mean(S2)
        print(f"n={n:2d} ||f_n||^2={L2:.6f}  incr={L2-L2prev:.6f}  direct cross={cross:.6f}  diag-||f_(n-1)||^2={diag-L2prev:.1e}  (3/8)<f_(n-1),f_(n-1)oA>={3/8*Jprev:.6f}  ||f_n-f_(n-1)||_1={np.mean(np.abs(f-prev[np.arange(M)%Mp])):.5f}", flush=True)
    prev, L2prev, Jprev = f, L2, J
