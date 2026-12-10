# CRAFTSMAN T018: bootstrap uncertainty of (alpha, beta) in T* = alpha P + beta R, by orbit-length band,
# for Li-Liao 2017 (695) and the stutter-free, a_max<=2 part of the 2404.16526 Euler set.
import csv, sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from heretic_T0xx_syzygy import syz
rs = list(csv.DictReader(open(__file__.rsplit('/', 1)[0] + '/data/liao2017_equal_mass.csv')))
rng = np.random.default_rng(1)
def boot(X, y, B=2000):
    c0, *_ = np.linalg.lstsq(X, y, rcond=None); cs = []
    for _ in range(B):
        i = rng.integers(0, len(y), len(y)); c, *_ = np.linalg.lstsq(X[i], y[i], rcond=None); cs.append(c)
    return c0, np.std(cs, axis=0)
X = []; y = []; N = []
for r in rs:
    s = syz(r['word'], 'P'); n = len(s); R = sum(s[i-1] == s[(i+1) % n] for i in range(n))
    X.append([n-R, R]); y.append(float(r['Tstar'])); N.append(n)
X = np.array(X, float); y = np.array(y); N = np.array(N)
for lo, hi in [(0, 1000), (0, 120), (120, 200), (200, 1000), (120, 1000)]:
    m = (N >= lo) & (N < hi); c, sd = boot(X[m], y[m])
    print(f'Li-Liao n_s in [{lo},{hi}) N={m.sum():3d}: alpha = {c[0]:.4f} +- {sd[0]:.4f}   beta = {c[1]:.4f} +- {sd[1]:.4f}   (alpha - pi/2 = {c[0]-np.pi/2:+.4f})')
