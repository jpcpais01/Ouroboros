"""CRAFTSMAN T012 (b2): free-fall (brake) orbits over the whole Agekyan-Anosova region D, equal unit masses.
Bodies 1,2 at (-1/2,0),(1/2,0), body 3 at (x,y) in D = {x>=0, y>=0, (x+1/2)^2+y^2<=1}; every triangle shape occurs once.
A brake orbit is time-symmetric, so its syzygy-free arc through t=0 has length 2*t1 (t1 = first syzygy).  gap* = 2 t1 |E|^{3/2}."""
import numpy as np, time
from craftsman_T012_lib import *
m = np.ones(3); LAG = 3*np.pi/np.sqrt(2)
N = 700
xs = (np.arange(N)+0.5)/N*0.5; ys = (np.arange(N)+0.5)/N
P = [(x, y) for x in xs for y in ys if (x+0.5)**2+y**2 <= 1]
X = np.zeros((len(P), 12)); Es = np.zeros(len(P))
for i, (x, y) in enumerate(P):
    q = np.array([[-0.5, 0], [0.5, 0], [x, y]]); q -= q.mean(0); X[i, :6] = q.ravel()
    Es[i] = energy(X[i], m)[0]
t0 = time.time(); out, rm = brake_batch(X, m, h=0.02, tmax=30.); print("points", len(P), "time %.1fs" % (time.time()-t0))
bad = out < 0; print("failures:", bad.sum())
g = out*np.abs(Es)**1.5
P = np.array(P)
np.save('craftsman_T012_brake_scan.npy', np.column_stack([P, g, rm]))
print("max gap* = %.6f at (x,y)=%s ; Lagrange value %.6f ; equilateral corner is (0,0.8660)" % (g.max(), P[g.argmax()], LAG))
print("number with gap* > LAG:", (g > LAG).sum(), "; > 6.6:", (g > 6.6).sum(), "; > 6.0:", (g > 6.0).sum(), " of", len(g))
idx = np.argsort(-g)[:15]
for i in idx: print("  x=%.5f y=%.5f gap*=%.6f rmin=%.2e dist to equilateral=%.4f" % (P[i, 0], P[i, 1], g[i], rm[i], np.hypot(P[i, 0], P[i, 1]-np.sqrt(3)/2)))
print("quantiles of gap*: ", np.quantile(g, [0, .1, .25, .5, .75, .9, .99, 1]))
# local maxima away from the equilateral corner
far = np.hypot(P[:, 0], P[:, 1]-np.sqrt(3)/2) > 0.15
i = np.argmax(np.where(far, g, -1)); print("max gap* at distance >0.15 from the corner: %.6f at %s" % (g[i], P[i]))
# coarse map
print("coarse map of gap* (rows y from 0.95 down, cols x from 0.02 to 0.48):")
for yy in np.arange(0.95, 0.0, -0.1):
    row = []
    for xx in np.arange(0.025, 0.5, 0.05):
        if (xx+0.5)**2+yy**2 > 1: row.append("  -- "); continue
        j = np.argmin((P[:, 0]-xx)**2+(P[:, 1]-yy)**2); row.append("%5.2f" % g[j])
    print("  y=%.2f " % yy + " ".join(row))
