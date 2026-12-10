# HERETIC (idea round): exact law of the full-depth register r = T^k a mod 3^m
# for a uniform among words of length k with exactly m odd steps (Terras: a mod 2^k <-> word).
# r = sum_{odd positions j} 3^{q_j} 2^{-(k-j)} mod 3^m, q_j = #odd steps after j.
# h_{k,m} = density of r wrt uniform on Z/3^m.  UI tail U(t) = Haar-integral of h over {h>t}.
import numpy as np, sys
from math import comb
def law(k, m):
    Q = 3**m
    inv2 = pow(2, -1, Q)
    # dp[q] = vector over s in Z/Q: number of suffixes (positions j..k-1) with q odd steps and partial sum s
    dp = [np.zeros(Q) for _ in range(m+1)]
    dp[0][0] = 1.0
    for j in range(k-1, -1, -1):
        w = pow(inv2, k-j, Q)  # 2^{-(k-j)}
        new = [d.copy() for d in dp]  # even step at j
        for q in range(m):            # odd step at j: add 3^q * w
            sh = (pow(3, q, Q) * w) % Q
            new[q+1] += np.roll(dp[q], sh)
        dp = new
    v = dp[m]
    assert abs(v.sum() - comb(k, m)) < 1e-6 * comb(k, m)
    return v / v.sum() * Q   # density h
def tails(h, ts=(2,4,8,16,32)):
    Q = len(h)
    return [h[h > t].sum() / Q for t in ts]
if __name__ == "__main__":
    print("k m  C(k,m)/3^m  max h   U(2)   U(4)   U(8)   U(16)  U(32)   L2^2")
    for m in range(6, int(sys.argv[1]) + 1):
        for k in (2*m - 2, 2*m, 2*m + 2, 2*m+4):
            h = law(k, m)
            print(f"{k:2d} {m:2d} {comb(k,m)/3**m:9.2f} {h.max():8.2f} " + " ".join(f"{u:.4f}" for u in tails(h)) + f"  {np.mean(h*h):7.3f}", flush=True)
