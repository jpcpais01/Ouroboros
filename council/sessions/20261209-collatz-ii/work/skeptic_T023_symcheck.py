# SKEPTIC T023: spot checks for the audit of VISIONARY T018 / INTUITIONIST T019.
import numpy as np
from mpmath import mp, mpf, log, exp
# (1) f_n(2x) = 2 f_n(x) for x = 1 mod 3 (Visionary 'bonus symmetry'), on Visionary's arrays
for n in (6, 10, 13):
    f = np.load('visionary_idea_fn_%d.npy' % n); M = 3 ** n
    assert len(f) == M
    x = np.arange(1, M, 3); err = np.max(np.abs(f[(2 * x) % M] - 2 * f[x]))
    print("n=%d  mean f=%.12f  max|f(2x)-2f(x)| over x=1(3): %.2e  class means(1,2 mod 3): %.6f %.6f"
          % (n, f.mean(), err, f[1::3].mean(), f[2::3].mean()))
# (2) F(q)=3^{q-1}/(2^q-1): sign of log F on (1,2) and q>2 (convexity argument)
for q in (1.2, 1.5, 1.9, 2.0, 2.1, 2.5, 3, 5):
    print("q=%.1f  F=%.6f" % (q, 3 ** (q - 1) / (2 ** q - 1)))
# (3) X*(K,m) and X*/17 for the resonant types quoted by the Craftsman
mp.dps = 30
for K, m in ((11, 7), (27, 17), (65, 41), (84, 53), (149, 94), (485, 306)):
    d = K * log(2) - m * log(3)
    X = 1 / (3 * (exp(d / m) - 1)) if d > 0 else 1 / (3 * (1 - exp(d / m)))
    print("(K,m)=(%d,%d) delta=%.3e X*=%.2f X*/17=%.2f" % (K, m, float(d), float(X), float(X / 17)))
