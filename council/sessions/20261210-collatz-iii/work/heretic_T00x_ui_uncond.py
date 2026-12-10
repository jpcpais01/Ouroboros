# Unconditioned Syracuse density f_m on Z/3^m via the stationarity recursion
# mu_m(x) = 1/2 mu_m(2x) + 1/2 [x=2 mod 3] mu_{m-1}((2x-1)/3)   (Atomless.lean form)
import numpy as np
def tails(h, ts=(2,4,8,16,32)):
    return [h[h > t].sum()/len(h) for t in ts]
mu = np.array([1.0])
print("m  max f   U(2)   U(4)   U(8)   U(16)  U(32)  L2^2")
for m in range(1, 15):
    Q = 3**m; x = np.arange(Q)
    b = np.zeros(Q)
    sel = (x % 3 == 2)
    b[sel] = 0.5 * mu[((2*x[sel] - 1)//3) % (Q//3)]
    out = np.zeros(Q); y = x.copy()
    for j in range(70):
        out += 0.5**j * b[y]; y = (2*y) % Q
    mu = out
    f = mu * Q
    if m >= 6:
        print(f"{m:2d} {f.max():7.2f} " + " ".join(f"{u:.4f}" for u in tails(f)) + f"  {np.mean(f*f):6.3f}  (sum={mu.sum():.6f})", flush=True)
