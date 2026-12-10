# CRAFTSMAN T012: does the Poisson tilt exp(-lambda*I(S)), lambda = 2/(3n) (no fitting), explain the
# pair statistics of solutions? Reweight uniform random 2-regular matrices by exp(-lambda*I) and compare
# the predicted solution means of every feature with the exhaustive solution means.
# Usage: python3 craftsman_T012_tilt.py n solfile.bin R
import sys, numpy as np
sys.path.insert(0, '.')
from craftsman_T012_pairstats import tables, pair_arrays, feats, load_solutions, random_2reg
n = int(sys.argv[1]); fn = sys.argv[2]; R = int(sys.argv[3])
G = tables(n); I, J = pair_arrays(n)
Sx, Sy = load_solutions(fn, n)
fs = feats(Sx, Sy, n, G, I, J)
fr = {}
B = 20000
for k in range(0, R, B):
    Rx, Ry = random_2reg(n, B)
    f = feats(Rx, Ry, n, G, I, J)
    for key in f: fr.setdefault(key, []).append(f[key])
fr = {k: np.concatenate(v) for k, v in fr.items()}
Ir = fr['I']
def tilt(lam):
    w = np.exp(-lam*(Ir-Ir.min())); return w/w.sum()
lam0 = 2/(3*n)
# fitted lambda: match the solutions' mean I
lo, hi = 0, 1.0
for _ in range(60):
    mid = (lo+hi)/2
    if (tilt(mid)*Ir).sum() > fs['I'].mean(): lo = mid
    else: hi = mid
lamf = (lo+hi)/2
w0 = tilt(lam0); wf = tilt(lamf)
ess0 = 1/(w0**2).sum(); essf = 1/(wf**2).sum()
print(f"n={n} sols={len(Sx)} R={R}  lambda0=2/(3n)={lam0:.4f}  fitted lambda={lamf:.4f}  ratio={lamf/lam0:.2f}  ESS={ess0:.0f},{essf:.0f}")
print(f"{'stat':>12} {'sol':>8} {'rand':>8} {'sd':>6} {'z_obs':>6} | {'pred0':>8} {'resid0':>7} | {'predF':>8} {'residF':>7}")
for key in fs:
    s = fs[key].mean(); r = fr[key]; sd = r.std()
    if sd == 0: continue
    p0 = (w0*r).sum(); pf = (wf*r).sum()
    print(f"{key:>12} {s:8.2f} {r.mean():8.2f} {sd:6.2f} {(s-r.mean())/sd:6.2f} | {p0:8.2f} {(s-p0)/sd:7.2f} | {pf:8.2f} {(s-pf)/sd:7.2f}")
