"""CRAFTSMAN T012 (b2) post-processing of the brake scan: points whose first run returned NaN or a stage distance < 1e-8
are re-run with the final integrator (collision of a pair, 1-e < 1e-13, counted as a syzygy: the limit of the whip)."""
import numpy as np
from craftsman_T012_lib import *
m = np.ones(3); LAG = 3*np.pi/np.sqrt(2)
D = np.load('craftsman_T012_brake_scan.npy'); P = D[:, :2]; g = D[:, 2].copy(); rm = D[:, 3].copy()
bad = np.where(~np.isfinite(g) | (rm < 1e-8))[0]; print("points to redo:", len(bad), "of", len(g))
for i in bad:
    q = np.array([[-0.5, 0], [0.5, 0], P[i]]); q -= q.mean(0); x = np.concatenate([q.ravel(), np.zeros(6)]); E = energy(x, m)[0]
    t, r, _ = first_zero(x, m, 0.01, tmax=30.); g[i] = 2*t*abs(E)**1.5; rm[i] = r
np.save('craftsman_T012_brake_scan.npy', np.column_stack([P, g, rm]))
print("all finite:", np.isfinite(g).all())
print("max gap* = %.6f at (x,y)=%s ; Lagrange value %.6f ; equilateral corner is (0,0.8660)" % (g.max(), P[g.argmax()], LAG))
print("number with gap* > LAG:", (g > LAG).sum(), "; > 6.6:", (g > 6.6).sum(), "; > 6.0:", (g > 6.0).sum(), " of", len(g))
for i in np.argsort(-g)[:6]: print("  x=%.5f y=%.5f gap*=%.6f rmin=%.2e dist to equilateral=%.4f" % (P[i, 0], P[i, 1], g[i], rm[i], np.hypot(P[i, 0], P[i, 1]-np.sqrt(3)/2)))
print("quantiles of gap* (0,10,25,50,75,90,99,100%): ", np.round(np.quantile(g, [0, .1, .25, .5, .75, .9, .99, 1]), 4))
d = np.hypot(P[:, 0], P[:, 1]-np.sqrt(3)/2)
for dd in [0.02, 0.05, 0.1, 0.2, 0.4]:
    i = np.argmax(np.where(d > dd, g, -1)); print("max gap* at distance > %.2f from the equilateral corner: %.5f at (%.4f, %.4f)" % (dd, g[i], P[i, 0], P[i, 1]))
# monotone? is gap* decreasing along rays from the corner
print("is the equilateral corner the only local maximum on the grid?  count strict local maxima (8 neighbours) with gap*>3:")
N = 700; G = np.full((N, N), np.nan); ix = np.round(P[:, 0]/0.5*N-0.5).astype(int); iy = np.round(P[:, 1]*N-0.5).astype(int); G[ix, iy] = g
cnt = []
for a in range(1, N-1):
    for b in range(1, N-1):
        c = G[a, b]
        if np.isfinite(c) and c > 3:
            nb = G[a-1:a+2, b-1:b+2].copy(); nb[1, 1] = -1
            if np.all(np.isfinite(nb)) and c > nb.max(): cnt.append((c, (a+0.5)/N*0.5, (b+0.5)/N))
cnt.sort(reverse=True); print("  ", len(cnt), "interior local maxima; top:", [(round(c, 4), round(x, 4), round(y, 4)) for c, x, y in cnt[:8]])
