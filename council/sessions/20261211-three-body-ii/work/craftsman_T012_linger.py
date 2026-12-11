"""CRAFTSMAN T012: what follows a long syzygy-free arc?  (HERETIC T008 H-ceiling, SCHOLAR T006 conjecture E.)
Brake orbits (free fall from rest) are time-symmetric: syzygies at +-t_1, +-t_2, ...  The mean scaled time per syzygy over
the symmetric window [-t_n, t_n] is R(n) = 2 t_n |E|^{3/2} / (2n-1)   (2n-1 gaps, the central one is 2 t_1).
Session I's raw ceiling for periodic orbits is T*/n_raw <= T8*/6 = 1.5396.  Here: R(n) over the Agekyan-Anosova region."""
import numpy as np, time
from craftsman_T012_lib import *
m = np.ones(3); LAG = 3*np.pi/np.sqrt(2); CEIL = 9.2376812507245497/6
N = 110; xs = (np.arange(N)+0.5)/N*0.5; ys = (np.arange(N)+0.5)/N
P = [(x, y) for x in xs for y in ys if (x+0.5)**2+y**2 <= 1]
nmaxs = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32]
Rall = np.full((len(P), len(nmaxs)), np.nan); t0 = time.time()
for i, (x, y) in enumerate(P):
    q = np.array([[-0.5, 0], [0.5, 0], [x, y]]); q -= q.mean(0); x0 = np.concatenate([q.ravel(), np.zeros(6)])
    E = energy(x0, m)[0]; s = abs(E)**1.5
    tz, xe, rm = scan(x0, m, 60.0/s, 0.02, nmax=5000); tz = tz*s
    for j, n in enumerate(nmaxs):
        if len(tz) >= n: Rall[i, j] = 2*tz[n-1]/(2*n-1)
P = np.array(P); print("grid points", len(P), "time %.0fs" % (time.time()-t0))
np.save('craftsman_T012_linger.npy', np.column_stack([P, Rall]))
print("ceiling of session I (eight): T8*/6 = %.4f;  Lagrange lifetime %.4f" % (CEIL, LAG))
print("  n   (window = 2n-1 gaps) | max over the region of R(n) | where (x,y) | fraction of the region with R(n) > 1.5396")
for j, n in enumerate(nmaxs):
    col = Rall[:, j]; ok = np.isfinite(col); i = np.nanargmax(col)
    print(f"  {n:3d}  ({2*n-1:3d} gaps)        | {col[i]:.4f} | ({P[i,0]:.4f},{P[i,1]:.4f}) | {(col[ok] > CEIL).mean():.4f}   (orbits with at least n syzygies in scaled time 60: {ok.sum()})")
# the best long-window orbits: list their gap sequences
j = nmaxs.index(16); best = np.argsort(-np.nan_to_num(Rall[:, j], nan=-1))[:4]
for i in best:
    x, y = P[i]; q = np.array([[-0.5, 0], [0.5, 0], [x, y]]); q -= q.mean(0); x0 = np.concatenate([q.ravel(), np.zeros(6)])
    E = energy(x0, m)[0]; s = abs(E)**1.5; tz, xe, rm = scan(x0, m, 60.0/s, 0.01, nmax=5000); tz = tz*s
    gaps = np.concatenate([[2*tz[0]], np.diff(tz)])[:16]
    print(f"  best R(16)={Rall[i,j]:.4f} at ({x:.4f},{y:.4f}): central gap and the next 15 gaps: " + " ".join(f"{g:.2f}" for g in gaps))
