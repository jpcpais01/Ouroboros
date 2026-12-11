"""CRAFTSMAN T012: numerical test of the ARCHITECT's lemma (W) of T009 (sufficient for S*):
   W(t0) := int_{t0-l/2}^{t0+l/2} Omega^2(t) s_h(t-t0)^2 dt  >=  3 sqrt2 pi |E|^{-1/2}   (equal unit masses, L=0, E<0),
s_h = side of the Lagrange homothetic solution of the same energy, l = 3 pi/sqrt2 |E|^{-3/2} its lifetime.
All states are scaled to E=-1; W0 = 3 sqrt2 pi = 13.3286."""
import numpy as np, ctypes
from craftsman_T012_lib import lib, _p, dp, energy
import craftsman_T012_search as S
lib.track.restype = ctypes.c_long
lib.track.argtypes = [dp, dp, ctypes.c_double, ctypes.c_double, dp, dp, ctypes.c_long]
m = np.ones(3); LAG = 3*np.pi/np.sqrt(2); W0 = 3*np.sqrt(2)*np.pi
# homothetic side s_h(tau), tau in [-LAG/2, LAG/2]: s=(3/2)(1-cos eta), t = c (eta - sin eta), c = sqrt((3/2)^3/3)
c = np.sqrt(1.5**3/3)
eta_grid = np.linspace(0, 2*np.pi, 200001); t_grid = c*(eta_grid-np.sin(eta_grid))-LAG/2; s_grid = 1.5*(1-np.cos(eta_grid))
def s_h(tau): return np.interp(tau, t_grid, s_grid, left=0.0, right=0.0)
def track(x, T, h0=0.004, nmax=4000000):
    x = np.ascontiguousarray(x, float); tb = np.zeros(nmax); ob = np.zeros(nmax)
    n = lib.track(_p(x), _p(m), h0, T, _p(tb), _p(ob), nmax); return tb[:n], ob[:n]
def Wfun(tb, ob, t0):
    sel = (tb >= t0-LAG/2) & (tb <= t0+LAG/2); t = tb[sel]; f = ob[sel]*s_h(t-t0)**2
    return np.trapezoid(f, t)
def scaled(x):
    E = energy(x, m)[0]; x = x.copy(); x[:6] *= abs(E); x[6:] /= np.sqrt(abs(E)); return x
if __name__ == "__main__":
    print("W0 = 3 sqrt2 pi =", W0)
    # (i) near-homothetic brake orbits: window centred on the brake instant; the orbit is time-symmetric
    print("(i) brake orbits, equilateral triangle with body 3 displaced by eps*(cos psi, sin psi); W(t0=0) - W0:")
    for psi in [0, 30, 60, 85, 270]:
        row = []
        for eps in [0.0, 1e-3, 1e-2, 3e-2, 1e-1]:
            q = np.array([[-0.5, 0], [0.5, 0], [0, np.sqrt(3)/2]]); q[2] += eps*np.array([np.cos(np.radians(psi)), np.sin(np.radians(psi))]); q -= q.mean(0)
            x = scaled(np.concatenate([q.ravel(), np.zeros(6)]))
            tb, ob = track(x, LAG/2+0.01); W = 2*np.trapezoid(ob[tb <= LAG/2]*s_h(tb[tb <= LAG/2])**2, tb[tb <= LAG/2]); row.append(W-W0)
        print(f"   psi={psi:3d}: eps=0, 1e-3, 1e-2, 3e-2, 1e-1 -> " + " ".join(f"{v:+.4e}" for v in row))
    # (ii) random L=0 trajectories at E=-1, sliding windows
    rng = np.random.default_rng(7); worst = (1e99, None); allmin = []
    for k in range(300):
        z = rng.normal(size=4); d = rng.normal(size=3); d /= np.linalg.norm(d)
        x = S.state([z[0]+1j*z[1], z[2]+1j*z[3]], d[0], d[1]+1j*d[2], rng.uniform(0, 1))
        tb, ob = track(x, 40.0, h0=0.01)
        if tb[-1] < 40: continue
        t0s = np.linspace(LAG/2, 40-LAG/2, 400); Ws = np.array([Wfun(tb, ob, t0) for t0 in t0s]); allmin.append(Ws.min())
        if Ws.min() < worst[0]: worst = (Ws.min(), k, t0s[Ws.argmin()])
    allmin = np.array(allmin)
    print(f"(ii) {len(allmin)} random L=0 solutions (E=-1, duration 40), 400 window centres each: min W = {allmin.min():.4f} (W0 = {W0:.4f}); "
          f"quantiles of the per-solution minimum 1/10/50%: {np.round(np.quantile(allmin,[.01,.1,.5]),2)}; number of solutions with min W < W0: {(allmin<W0).sum()}")
    # (iii) brake orbits over the Agekyan-Anosova region, window centred on the brake instant and sliding
    N = 60; best = (1e99, None); cnt = 0; below = 0
    for x_ in (np.arange(N)+0.5)/N*0.5:
        for y_ in (np.arange(N)+0.5)/N:
            if (x_+0.5)**2+y_**2 > 1: continue
            q = np.array([[-0.5, 0], [0.5, 0], [x_, y_]]); q -= q.mean(0); x = scaled(np.concatenate([q.ravel(), np.zeros(6)]))
            tb, ob = track(x, 12.0, h0=0.01); tb2 = np.concatenate([-tb[::-1], tb[1:]]); ob2 = np.concatenate([ob[::-1], ob[1:]])
            Ws = [Wfun(tb2, ob2, t0) for t0 in np.linspace(-8, 8, 161)]; w = min(Ws); cnt += 1; below += (w < W0)
            if w < best[0]: best = (w, (x_, y_), np.linspace(-8, 8, 161)[int(np.argmin(Ws))])
    print(f"(iii) {cnt} brake orbits over the region, 161 window centres in [-8,8]: min W = {best[0]:.4f} at (x,y)=({best[1][0]:.4f},{best[1][1]:.4f}), t0={best[2]:.2f}; orbits with a window below W0: {below}")
