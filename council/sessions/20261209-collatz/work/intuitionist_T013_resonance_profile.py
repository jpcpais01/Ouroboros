"""INTUITIONIST T013 (b): 'the coefficient only sees the real size of xi'.
Picture: e(xi X_n/3^n) is coherent while the integers xi*2^{-S_k} (k<tau) stay below 3^{n+1-k}, i.e. a
reversed walk hugs the line of slope log2 3 shifted by log2 xi.  Prediction (P1): for xi = u*2^s with u a
small odd integer prime to 3, |muhat_n(xi)| depends (up to a bounded factor) only on the effective
log-frequency sigma = log2(u) + s - n*log2(3), with the same profile as u=1.  So frequencies u*2^s fill in the
non-integer sigma and M(n) need not be attained at a pure power of 2 for large n (tests CRAFTSMAN C1).
Uses CRAFTSMAN's single-frequency DP muhat (craftsman_idea_syrac2.py)."""
import math, numpy as np, sys
from craftsman_idea_syrac2 import muhat
L3 = math.log2(3)
for n in [int(a) for a in (sys.argv[1:] or [30, 60])]:
    rows = []
    for u in [1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43, 47]:
        for s in range(0, int(n*L3)+4):
            sig = s + math.log2(u) - n*L3
            if -11 < sig < 1:
                rows.append((sig, u, s, abs(muhat(u*2**s, n))))
    rows.sort()
    best = max(rows, key=lambda r: r[3])
    best1 = max((r for r in rows if r[1] == 1), key=lambda r: r[3])
    print(f"n={n}: best over u*2^s: u={best[1]} s={best[2]} sigma={best[0]:.3f} |mu|={best[3]:.4e};"
          f"  best pure 2^s: s={best1[2]} sigma={best1[0]:.3f} |mu|={best1[3]:.4e}")
    # envelope: bin sigma in width-0.5 bins, report min/max of log|mu| across u in each bin
    for b in np.arange(-11, 1, 0.5):
        sel = [r for r in rows if b <= r[0] < b+0.5]
        if not sel: continue
        lv = [math.log10(r[3]) for r in sel]
        p1 = [math.log10(r[3]) for r in sel if r[1] == 1]
        print(f"   sigma in [{b:5.1f},{b+.5:5.1f}): n_freq={len(sel):2d}  log10|mu| min {min(lv):6.2f} max {max(lv):6.2f}"
              + (f"   (u=1: {p1[0]:6.2f})" if p1 else ""))
    sys.stdout.flush()
