# First-passage points: exact enumeration over N in [X,2X).  INTUITIONIST T029.
# Prediction (fresh_residue + pipe): passage point x = T^tau N is exactly equidistributed mod q (3 not| q)
# up to a boundary error that becomes visible only when q exceeds the fresh length X/2^tau of the piece;
# mod 3^k it is NOT uniform (word data), and the 3-part and prime-to-3 part are independent.
import numpy as np, sys
def run(LX, LZ):
    X = 1 << LX; Z = 1 << LZ
    N = np.arange(X, 2 * X, dtype=np.int64)
    x = N.copy(); tau = np.zeros(X, dtype=np.int64)
    act = x >= Z
    while act.any():
        idx = np.nonzero(act)[0]
        v = x[idx]; odd = (v & 1).astype(bool)
        v = np.where(odd, (3 * v + 1) >> 1, v >> 1)
        x[idx] = v; tau[idx] += 1
        act[idx] = v >= Z
    assert x.max() < Z and x.min() >= Z // 2
    fresh = LX - tau  # log2 of the fresh length of the piece
    print(f"X=2^{LX}, Z=2^{LZ} (theta={LZ/LX:.3f}); tau mean {tau.mean():.2f}, median {np.median(tau):.0f}, "
          f"fresh bits median {np.median(fresh):.1f}, 5% {np.percentile(fresh,5):.1f}, 1% {np.percentile(fresh,1):.1f}")
    def tv(q, arr=x):
        c = np.bincount(arr % q, minlength=q) / len(arr)
        return 0.5 * np.abs(c - 1.0 / q).sum()
    out = []
    for k in range(1, LZ - 1):
        out.append(("2^%d" % k, tv(1 << k)))
    for q in [5, 7, 25, 35, 125, 625, 3125, 15625, 78125]:
        out.append((str(q), tv(q)))
    for k in range(1, 9):
        out.append(("3^%d" % k, tv(3 ** k)))
    for name, t in out:
        print(f"  TV(x mod {name:>7}) = {t:.5f}")
    # independence of 3-part and 2-part: joint vs product
    for k3, k2 in [(3, 6), (5, 10), (7, 12)]:
        a = x % 3 ** k3; b = x % (1 << k2)
        J = np.bincount(a * (1 << k2) + b, minlength=3 ** k3 << k2).reshape(3 ** k3, 1 << k2) / len(x)
        P = np.outer(J.sum(1), J.sum(0))
        print(f"  TV(joint(mod 3^{k3}, mod 2^{k2}), product) = {0.5*np.abs(J-P).sum():.5f}   "
              f"(TV of 3-marginal from uniform {0.5*np.abs(J.sum(1)-3.0**-k3).sum():.4f})")
    # residue resolution split by fresh bits: TV mod 2^k on pieces with fresh>=k+4 vs fresh<k
    for k in [8, 12, 16]:
        good = fresh >= k + 4; bad = fresh < k - 2
        print(f"  mod 2^{k}: TV on pieces with fresh>=k+4: {tv(1<<k, x[good]):.5f} (n={good.sum()}),"
              f" fresh<k-2: {tv(1<<k, x[bad]) if bad.sum()>0 else float('nan'):.5f} (n={bad.sum()})")
for LX, LZ in [(24, 22), (24, 20), (24, 17)]:
    run(LX, LZ); sys.stdout.flush()
