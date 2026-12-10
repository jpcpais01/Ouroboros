# SCHOLAR: (1) exact f_n(c) = Haar prob that beta, beta+c are NOT balanced-merged by time n
#   (balanced: T^t x = T^t(x+c) with equal odd-step counts), computed on residues r < 2^n.
# (2) test of shift-stability prediction: for y fixed, share of N in B(y) with N+1 in B(y), as X grows.
import numpy as np, sys
def T(x):
    odd = x & 1
    return np.where(odd==1, (3*x+1)>>1, x>>1), odd
def f(n, c):
    r = np.arange(2**n, dtype=np.int64) + 2**n   # lift to avoid tiny orbits (lift-independent event)
    a, b = r.copy(), r + c
    qa = np.zeros_like(r); qb = np.zeros_like(r)
    merged = np.zeros(r.shape, bool)
    for t in range(1, n+1):
        a, oa = T(a); b, ob = T(b); qa += oa; qb += ob
        merged |= (a == b) & (qa == qb)
    return 1 - merged.mean()
print("n  f_n(1)  sqrt(n)f_n(1)  f_n(2)  f_n(3)  f_n(7)")
for n in range(4, 25, 2):
    v = [f(n, c) for c in (1, 2, 3, 7)]
    print(n, "%.4f %.3f %.4f %.4f %.4f" % (v[0], np.sqrt(n)*v[0], v[1], v[2], v[3]))
    sys.stdout.flush()
