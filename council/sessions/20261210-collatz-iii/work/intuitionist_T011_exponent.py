# Intuitionist T011: explicit exponent c0(alpha) in atom(x) << (alpha-1)^{-1} x^{-c0(alpha)} (Lemma A, LD route).
# n = theta*log_3 x Syracuse steps; three terms: path count x^{-1+theta*log_3 2}, LD x^{-theta*I(beta)/ln3},
# 2-adic counting error x^{theta+(alpha^2-1)-alpha};  beta = log2 3 + (alpha^2-1) ln3/(theta ln2) must be < 2.
from mpmath import mp, mpf, log, findroot
import numpy as np
mp.dps=20
def I(b): b=mpf(b); return b*log(2)+(b-1)*log(b-1)-b*log(b)
L23=log(3)/log(2)
print("I(log2 3) =", I(L23), "  I/ln3 =", I(L23)/log(3), "  c0(1+) =", (I(L23)/log(3))/(1+I(L23)/log(3)))
for al in [1.001,1.01,1.02,1.05,1.08]:
    best=(-1,None)
    for th in np.linspace(0.01,0.999,5000):
        b=L23+(al*al-1)*log(3)/(th*log(2))
        if b>=2: continue
        e=min(1-th*log(2)/log(3), th*I(b)/log(3), al-th-(al*al-1))
        if e>best[0]: best=(float(e),th)
    print(f"alpha={al}: c0={best[0]:.4f} at theta={best[1]:.3f}")
