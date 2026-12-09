"""WARNING (CRAFTSMAN, same turn): this file computes sum_k 3^{n-k} 2^{-S_k}, the WRONG pairing; it is NOT Tao's Syracuse variable.
Kept only as a record of the error. The correct computation is craftsman_idea_syrac2.py.
CRAFTSMAN: same computation as craftsman_idea_syrac.py, memory-lean, for one large n.
Prints M(n), RMS of |mu^| over 3∤xi, top 8 coefficients with xi in base 3, and saves top-1000 (xi,|mu^|)."""
import numpy as np, sys, time
from craftsman_idea_syrac_WRONGPAIRING import mult_geom

def layers32(n):
    N = 3**n; out = []
    for v in range(n):
        L = 2*3**(n-v-1)
        pw = np.empty(L, dtype=np.int64); pw[0] = 1; k = 1
        while k < L:
            m = min(k, L-k); pw[k:k+m] = (pw[:m] * pow(2, k, N)) % N; k += m
        out.append(((pw * (3**v)) % N).astype(np.int32 if N < 2**31 else np.int64))
        del pw
    return out

n = int(sys.argv[1]); N = 3**n; t = time.time()
lay = layers32(n)
mu = np.zeros(N); mu[1] = 1.0
mu = mult_geom(mu, lay)
for j in range(n-1, 0, -1):
    mu = np.roll(mu, 3**(n-j)); mu = mult_geom(mu, lay)
del lay
F = np.abs(np.fft.rfft(mu)); del mu        # xi in [0, N/2]; |mu^(-xi)| = |mu^(xi)|
xi = np.arange(len(F)); F[xi % 3 == 0] = 0
cnt = 2*int((xi % 3 != 0).sum())
rms = np.sqrt(2*(F**2).sum()/cnt)
o = np.argsort(-F)[:1000]
np.save(f"/tmp/syrac_top_{n}.npy", np.stack([o, F[o]]))
print(f"n={n} M={F[o[0]]:.8f} rms={rms:.3e} M/rms={F[o[0]]/rms:.1f} time={time.time()-t:.0f}s")
for k in o[:8]: print("  ", k, f"{F[k]:.6f}", np.base_repr(int(k), 3))
