# Split Phi_j(2^r) = C + R, C = E[e(Z); K_r >= j] (coherent, Z = 2^r X_j / 3^j real), R = rest (involves phi(m)).
# C by importance sampling: gaps ~ Geom(p), p = 1/log2(3) (tilted to put A_j near j log2 3); LR = prod 2^-g / (p (1-p)^(g-1)).
import numpy as np, math, sys
sys.path.insert(0, '.')
from craftsman_T027_window import run
rng = np.random.default_rng(12345)
p = 1/math.log2(3)
def coherent(j, r, n=4_000_000, batch=500_000):
    acc = 0j; acc2 = 0.0; accP = 0.0
    for _ in range(n//batch):
        g = rng.geometric(p, size=(batch, j)).astype(np.float64)
        A = np.cumsum(g, axis=1)
        logLR = (-g*math.log(2) - math.log(p) - (g-1)*math.log(1-p)).sum(axis=1)
        ok = A[:, -1] <= r
        k = np.arange(1, j+1)
        Z = (np.exp((r - A)*math.log(2) + (k-1-j)*math.log(3))).sum(axis=1)
        w = np.exp(logLR)*ok
        acc += (w*np.exp(2j*np.pi*Z)).sum(); accP += w.sum(); acc2 += (w**2).sum()
    N = (n//batch)*batch
    return acc/N, accP/N, math.sqrt(acc2/N)/math.sqrt(N)
lo, hi = -10, 200
for j in (20, 30, 40, 60, 80, 100):
    _, _, res = run(j, lo, hi, 3, levels_out={j})
    s0, G = res[j]
    seg = np.abs(G[lo-s0:hi-s0+1]); r = lo + int(seg.argmax()); Phi = G[r - s0]
    C, P, se = coherent(j, r)
    R = Phi - C
    print(f"j={j:3d} r={r:3d} |Phi|={abs(Phi):.4e}  P(K_r>=j)={P:.4e}  |C|={abs(C):.4e} (se {se:.1e})  |C|/P*j={abs(C)/P*j:.3f}  |R|={abs(R):.4e}  |R|/|C|={abs(R)/abs(C):.3f}  arg(C/Phi)={math.degrees(np.angle(C/Phi)):+.1f}deg", flush=True)
