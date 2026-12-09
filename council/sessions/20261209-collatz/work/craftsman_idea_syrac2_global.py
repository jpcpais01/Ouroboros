"""CRAFTSMAN: full-FFT check that the global max over 3∤xi of |mu_n^(xi)| sits at xi = ±2^s (n = 14, 15)."""
import numpy as np, sys
from craftsman_idea_syrac2 import syrac_law
for n in [int(a) for a in sys.argv[1:]]:
    N = 3**n; mu = syrac_law(n); F = np.abs(np.fft.rfft(mu)); del mu
    xi = np.arange(len(F)); F[xi % 3 == 0] = 0
    o = np.argsort(-F)[:6]
    pw = {pow(2, s, N): s for s in range(2*3**(n-1))}
    desc = [f"{int(k)}={'2^%d' % pw[k] if k in pw else ('-2^%d' % pw[N-k] if (N-k) in pw else '?')}:{F[k]:.4e}" for k in o]
    print(n, " | ".join(desc), flush=True)
