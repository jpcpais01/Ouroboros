# HERETIC T011: tilted Syracuse laws f^{(p)}_m (gaps iid Geom(p)); predicted density tail index q_c(p):
# F_p(q) = 3^{q-1} p^q / (1-(1-p)^q) = 1  (diagonal/ladder mechanism of V-019(C); q_c(1/2)=2).
# Measured: local slope of log Haar{f>t} vs log t, t in [8,64], m=14.  UI needs q_c>1 (p < ~0.61, entropy = log 3).
import numpy as np
from scipy.optimize import brentq
def f_tilt(m, p, amax=90):
    f = np.ones(1)
    for i in range(1, m+1):
        Q, Qp = 3**i, 3**(i-1); x = np.arange(Q, dtype=np.int64); fn = np.zeros(Q); p2 = 1
        for a in range(1, amax):
            p2 = (p2*2) % Q; mask = (p2*x) % 3 == 1
            fn[mask] += 3.0*p*(1-p)**(a-1) * f[(((p2*x[mask]-1) % Q)//3) % Qp]
        f = fn
    return f
def qc(p):
    F = lambda q: (q-1)*np.log(3) + q*np.log(p) - np.log(1-(1-p)**q)
    return brentq(F, 1.0001, 6) if F(1.0001) < 0 else 1.0
m = 14
print("p     q_c(p)  pred slope -q_c | measured slope logHaar{f>t} (t=8..64) | U(4)   U(16)  U(64)")
for p in (0.40, 0.45, 0.48, 0.50, 0.52, 0.55, 0.58):
    f = f_tilt(m, p); ts = np.array([8, 16, 32, 64.])
    H = np.array([(f > t).mean() for t in ts])
    sl = np.polyfit(np.log(ts), np.log(H), 1)[0]
    print(f"{p:.2f}  {qc(p):.3f}  {-qc(p):+.3f}          | {sl:+.3f}  (Haar{{f>8}}={H[0]:.2e}, {{f>64}}={H[-1]:.2e}) | "
          + " ".join(f"{f[f>t].sum()/len(f):.4f}" for t in (4,16,64)), flush=True)
