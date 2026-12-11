"""CRAFTSMAN T012 (b3) check: what the 'polished' maxima of the search are.  On the exactly homothetic Lagrange orbit the
arc ends in triple collision and the numerical 'first syzygy' is round-off; the value returned is LAG +- noise.
Here: the homothetic orbit at several phases (K/U), and tiny shape perturbations of it, with the excess over LAG."""
import numpy as np
from craftsman_T012_search import *
print("LAG =", LAG)
xi0 = np.array([1, 1j])/np.sqrt(2)      # equilateral: |xi1|=|xi2|, phase 90 deg
print("exact homothetic states: K/U, a-sign -> gap* - LAG")
for lam in [1e-6, 0.1, 0.5, 0.9]:
    for sg in [1, -1]:
        x = state(xi0, sg*1.0, 0.0, lam); print("  K/U=%.6f a=%+d : %+.3e" % (lam, sg, gap_of(x)-LAG))
print("perturbed (shape displaced by delta along 2 directions; shape velocity gam): gap* - LAG")
rng = np.random.default_rng(0); worst = -9
for delta in [1e-2, 1e-3, 1e-4]:
    vals = []
    for k in range(400):
        z = rng.normal(size=4); dxi = (z[0]+1j*z[1], z[2]+1j*z[3]); d = rng.normal(size=3); d /= np.linalg.norm(d)
        x = state(xi0+delta*np.array(dxi), d[0], delta*(d[1]+1j*d[2])*rng.uniform(0, 3), rng.uniform(0, 1))
        vals.append(gap_of(x)-LAG)
    vals = np.array(vals); worst = max(worst, vals.max())
    print("  delta=%.0e: 400 random near-homothetic arcs (random phase, random small shape displacement AND shape velocity): max %+.3e, min %+.3e, #positive %d" % (delta, vals.max(), vals.min(), (vals > 0).sum()))
