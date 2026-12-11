"""CRAFTSMAN T012 (b2) summary of the brake scan (craftsman_T012_brake_scan.npy: x, y, gap*, min distance).
Values < 0 (integrator error code) or > 3 pi (impossible by Theorem S) are numerical failures: they all sit in the corner
where body 3 starts on top of body 2 (a binary released from rest falls radially: an exact collision in double precision)."""
import numpy as np
LAG = 3*np.pi/np.sqrt(2)
D = np.load('craftsman_T012_brake_scan.npy'); P = D[:, :2]; g = D[:, 2]; rm = D[:, 3]
bad = (g < 0) | (g > 3*np.pi) | ~np.isfinite(g)
print(f"grid points {len(g)}; numerical failures {bad.sum()} (all with r23(0) < {np.hypot(P[bad,0]-0.5, P[bad,1]).max():.4f})")
g = g[~bad]; P = P[~bad]; rm = rm[~bad]
print(f"max gap* = {g.max():.6f} at (x,y) = ({P[g.argmax(),0]:.5f}, {P[g.argmax(),1]:.5f});  LAG = {LAG:.6f};  equilateral corner = (0, 0.86603)")
print(f"number with gap* > LAG: {(g > LAG).sum()};  > 6.6: {(g > 6.6).sum()};  > 6.0: {(g > 6.0).sum()}")
d = np.hypot(P[:, 0], P[:, 1]-np.sqrt(3)/2)
for dd in [0.01, 0.02, 0.05, 0.1, 0.2, 0.4, 0.7]:
    i = np.argmax(np.where(d > dd, g, -1)); print(f"   max gap* at distance > {dd:.2f} from the equilateral corner: {g[i]:.5f} at ({P[i,0]:.4f}, {P[i,1]:.4f})")
print("quantiles of gap* (0,10,25,50,75,90,99,100%):", np.round(np.quantile(g, [0, .1, .25, .5, .75, .9, .99, 1]), 4))
# deficit law near the corner: LAG - gap* against distance
s = (d < 0.03) & (d > 0.002); p = np.polyfit(np.log(d[s]), np.log(LAG-g[s]), 1)
print(f"near the corner (0.002<d<0.03, {s.sum()} points): log(LAG-gap*) = {p[0]:.3f} log d + {p[1]:.3f}   [predicted slope 6/(1+sqrt13) = {6/(1+np.sqrt(13)):.4f}]")
print("coarse map of gap* (rows: y from 0.95 down; columns: x = 0.025 ... 0.475):")
for yy in np.arange(0.95, 0.0, -0.1):
    row = []
    for xx in np.arange(0.025, 0.5, 0.05):
        if (xx+0.5)**2+yy**2 > 1: row.append("  -- "); continue
        j = np.argmin((P[:, 0]-xx)**2+(P[:, 1]-yy)**2); row.append("%5.2f" % g[j])
    print("  y=%.2f " % yy + " ".join(row))
