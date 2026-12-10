# Independence of the 3-adic and 2-adic parts of the passage point, with a shuffled control (same marginals,
# independent by construction) to calibrate finite-sample TV.  INTUITIONIST T029.
import numpy as np
LX, LZ = 24, 22
X = 1 << LX; Z = 1 << LZ
x = np.arange(X, 2 * X, dtype=np.int64); tau = np.zeros(X, dtype=np.int64)
act = x >= Z
while act.any():
    idx = np.nonzero(act)[0]; v = x[idx]
    v = np.where((v & 1).astype(bool), (3 * v + 1) >> 1, v >> 1); x[idx] = v; tau[idx] += 1; act[idx] = v >= Z
fresh = LX - tau
rng = np.random.default_rng(1)
def jtv(a, b, k3, k2):
    J = np.bincount(a * (1 << k2) + b, minlength=3 ** k3 << k2).reshape(3 ** k3, 1 << k2) / len(a)
    return 0.5 * np.abs(J - np.outer(J.sum(1), J.sum(0))).sum()
print(f"X=2^{LX} Z=2^{LZ}")
for k3, k2 in [(2, 4), (3, 6), (4, 8), (5, 10)]:
    for label, sel in [("all", np.ones(X, bool)), (f"fresh>={k2+3}", fresh >= k2 + 3)]:
        y = x[sel]; a = y % 3 ** k3; b = y % (1 << k2)
        print(f"  mod 3^{k3} x 2^{k2} [{label:>10}, n={sel.sum()}]: TV(joint,product)={jtv(a,b,k3,k2):.5f}"
              f"  shuffled control={jtv(a, rng.permutation(b), k3, k2):.5f}")
