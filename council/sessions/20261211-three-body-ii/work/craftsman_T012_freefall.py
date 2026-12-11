"""CRAFTSMAN: periodic FREE-FALL (brake) orbits of the equal-mass problem and their T*/n_raw (HERETIC T008 H-ceiling,
ARCHITECT T009 item 2: is there an L=0 periodic orbit with T*/n_raw > T8*/6 = 1.5396?).
A free fall from rest at (x,y) of the Agekyan-Anosova region that comes to rest again at time t_b is periodic with period
2 t_b (it retraces itself).  v(t_b)=0 is 3 independent equations (P=0, L=0 hold) for the 3 unknowns (x, y, t_b).
Step 1: grid over the region, local minima of K/U along each orbit (candidates).  Step 2: least squares on v(t_b; x, y).
Step 3: syzygies in (0, t_b) -> n_raw = 2 * that number, T* = 2 t_b |E|^{3/2}."""
import numpy as np, ctypes, sys, time
from scipy.optimize import least_squares
from craftsman_T012_lib import lib, _p, dp, energy, scan, flow
lib.kmins.restype = ctypes.c_long
lib.kmins.argtypes = [dp, dp, ctypes.c_double, ctypes.c_double, dp, dp, ctypes.c_long]
m = np.ones(3); CEIL = 9.2376812507245497/6; LAG = 3*np.pi/np.sqrt(2)
def ic(x, y):
    q = np.array([[-0.5, 0], [0.5, 0], [x, y]]); q -= q.mean(0); return np.concatenate([q.ravel(), np.zeros(6)])
def kmins(x0, T, h0=0.02, nmax=20000):
    tb = np.zeros(nmax); kb = np.zeros(nmax); n = lib.kmins(_p(np.ascontiguousarray(x0)), _p(m), h0, T, _p(tb), _p(kb), nmax)
    return tb[:n], kb[:n]
def resid(p, h0=0.005):
    x, y, t = p; x0 = ic(x, y); E = energy(x0, m)[0]; xe = flow(x0, m, t, h0)
    return xe[6:]/np.sqrt(abs(E))                       # velocities in units of sqrt|E|
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 160; TS = float(sys.argv[2]) if len(sys.argv) > 2 else 40.0; t0 = time.time(); cands = []
    for x in (np.arange(N)+0.5)/N*0.5:
        for y in (np.arange(N)+0.5)/N:
            if (x+0.5)**2+y**2 > 1: continue
            x0 = ic(x, y); E = energy(x0, m)[0]; s = abs(E)**1.5
            tb, kb = kmins(x0, TS/s)
            for t, k in zip(tb, kb):
                if k < 1e-3 and t*s > 0.5: cands.append((k, x, y, t))
    cands.sort(); print(f"grid N={N}: {len(cands)} candidate minima of K/U < 1e-3 in scaled time {TS}; {time.time()-t0:.0f}s", flush=True)
    found = []
    for k, x, y, t in cands[:3000]:
        try: r = least_squares(resid, [x, y, t], xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=60)
        except Exception: continue
        x, y, t = r.x
        if np.max(np.abs(r.fun)) > 1e-8 or not (0 < y and abs(x) < 0.6) or t <= 0: continue
        x0 = ic(x, y); E = energy(x0, m)[0]; s = abs(E)**1.5
        if any(abs(t*s-f[2]) < 1e-5 and abs(x-f[0]) < 1e-6 and abs(y-f[1]) < 1e-6 for f in found): continue
        tz, xe, rm = scan(x0, m, t, 0.005); nz = len(tz)
        r2 = resid(r.x, 0.0025)
        if nz == 0 or np.max(np.abs(r2)) > 1e-6: continue          # step-sensitive (near-collision) solutions are dropped
        found.append((x, y, t*s, nz, rm, np.max(np.abs(r.fun)), np.max(np.abs(r2)), np.diff(np.concatenate([[-tz[0]], tz, [2*t-tz[-1]]]))*s if nz else np.array([])))
    print(f"converged periodic free-fall orbits (max |v(t_b)|/sqrt|E| < 1e-8 at h0=0.005 and < 1e-6 at h0/2): {len(found)}; {time.time()-t0:.0f}s")
    found.sort(key=lambda f: -f[2]/max(f[3], 1))
    print("ceiling T8*/6 = %.6f.  Columns: x y | T*=2 t_b|E|^1.5 | n_raw=2*syz(0,t_b) | T*/n_raw | r_min | |v| at h0, h0/2 | largest gap* (Lagrange lifetime %.4f)" % (CEIL, LAG))
    for f in found:
        x, y, ts, nz, rm, e1, e2, gaps = f
        print(f"  {x:.10f} {y:.10f} | {2*ts:10.6f} | {2*nz:4d} | {ts/max(nz,1):.6f}{' ABOVE' if ts/max(nz,1) > CEIL else ''} | {rm:.2e} | {e1:.1e} {e2:.1e} | {gaps.max() if len(gaps) else float('nan'):.4f}")
    np.save('craftsman_T012_freefall.npy', np.array([f[:7] for f in found]))
