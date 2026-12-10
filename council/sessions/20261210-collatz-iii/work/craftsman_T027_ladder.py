# Random-walk model of sum_{a in [X,2X)} nu(a) = E #(strict running minima of the orbit in a dyadic window):
# walk steps +log2(3/2) or -1 (prob 1/2 each), started far above; count strict record lows in [0,1) (log2 scale).
import numpy as np
rng = np.random.default_rng(7); n = 2_000_000; up = np.log2(1.5)
x = np.full(n, 40.0) + rng.random(n); mn = x.copy(); cnt = np.zeros(n)
alive = np.ones(n, bool)
for _ in range(2000):
    st = np.where(rng.random(n) < 0.5, up, -1.0); x = x + st
    rec = x < mn; mn = np.where(rec, x, mn)
    cnt += rec & (x >= 0) & (x < 1)
    if (mn < 0).all(): break
print("model E#records in a dyadic window:", cnt.mean(), "+-", cnt.std()/np.sqrt(n))
