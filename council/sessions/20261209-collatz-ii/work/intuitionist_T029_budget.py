# Bit budget constants and the "stayers" count.  INTUITIONIST T029.
import numpy as np, math
from scipy.optimize import minimize_scalar
kap = 2 / math.log(4 / 3)
print("kappa =", kap, " steps per bit of height kappa*ln2 =", kap * math.log(2))
print("budget exponent log_3 4 =", math.log(4, 3), " Korec log_4 3 =", math.log(3, 4))
print("digits needed per odd step: 2*(kappa ln2 - 1)/(kappa ln2 * log2 3) =",
      2 * (kap * math.log(2) - 1) / (kap * math.log(2) * math.log2(3)))
r = minimize_scalar(lambda l: 0.5 * (1.5 ** l + 0.5 ** l), bounds=(0, 2), method="bounded")
print("rho = min_l E e^{l X} =", r.fun, " at l =", r.x, " log2 rho =", math.log2(r.fun))
for L in [16, 18, 20, 22]:
    y = 1 << L
    x = np.arange(y, 2 * y, dtype=np.int64); ok = np.ones(y, bool)
    for _ in range(L):
        x = np.where(x & 1, (3 * x + 1) >> 1, x >> 1); ok &= x >= y
    c = ok.sum()
    print(f"y=2^{L}: #{{x in [y,2y): T^j x >= y, j<=log2 y}} = {c},  count/y = {c/y:.4e},"
          f"  log_y(count) = {math.log(c)/math.log(y):.4f},  rho^L = {r.fun**L:.4e}")
