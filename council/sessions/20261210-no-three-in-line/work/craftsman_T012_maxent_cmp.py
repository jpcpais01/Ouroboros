# CRAFTSMAN T012: compare exhaustive solutions with the max-entropy 2-regular ensemble exp(-lambda*I)
# calibrated so that its mean I equals the solutions' mean I. Residual z-scores measure what pair
# statistics see BEYOND the single functional I. Usage: python3 craftsman_T012_maxent_cmp.py n solfile
import sys, subprocess, numpy as np
sys.path.insert(0, '.')
from craftsman_T012_pairstats import tables, pair_arrays, feats, load_solutions
n = int(sys.argv[1]); fn = sys.argv[2]; NS = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
G = tables(n); I, J = pair_arrays(n)
Sx, Sy = load_solutions(fn, n); fs = feats(Sx, Sy, n, G, I, J); target = fs['I'].mean()
def run(lam, ns, seed, out):
    r = subprocess.run(['/tmp/cr/maxent', str(n), str(lam), str(ns), '2', str(seed), out], capture_output=True, text=True).stdout
    return float(r.split('meanI=')[1].split()[0]), r.strip()
lo, hi = 0.0, 1.0
for it in range(14):
    mid = (lo+hi)/2; m, _ = run(mid, 3000, it+1, '/tmp/cr/cal.bin')
    if m > target: lo = mid
    else: hi = mid
lam = (lo+hi)/2
_, line = run(lam, NS, 999, f'/tmp/cr/me{n}.bin')
print(f"n={n} solutions={len(Sx)} target meanI={target:.2f} calibrated lambda={lam:.4f} (lambda*3n/2={lam*1.5*n:.2f})  {line}")
Mx, My = load_solutions(f'/tmp/cr/me{n}.bin', n); fm = feats(Mx, My, n, G, I, J)
print(f"{'stat':>12} {'sol':>8} {'maxent':>8} {'sd':>6} {'resid_z':>7} {'sol_sd':>7}")
for k in fs:
    sd = fm[k].std()
    if sd == 0: continue
    print(f"{k:>12} {fs[k].mean():8.2f} {fm[k].mean():8.2f} {sd:6.2f} {(fs[k].mean()-fm[k].mean())/sd:7.2f} {fs[k].std():7.2f}")
