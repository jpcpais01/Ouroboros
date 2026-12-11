"""CRAFTSMAN T012 (b3): global hunt for a counterexample to Conjecture S* (equal unit masses, L=0, E<0):
   C* = sup |E|^{3/2} * (length of a syzygy-free arc) = 3 pi/sqrt 2 ?
A syzygy-free arc is sampled through an interior point: random L=0 state, integrate forward and backward to the first
syzygy.  The state space mod rotation and scale is 5-dimensional; sampling is uniform in shape (Hopf sphere), uniform in
the direction of (rho', shape velocity), and K/U = lambda ~ uniform(0,1).  Every state is rescaled to E=-1, and the
integration is allowed to run to t=12 > 3 pi in each direction (Theorem S says a syzygy must occur before 3 pi).
usage: search.py seed nsamples"""
import sys, numpy as np, time
from scipy.optimize import minimize
from craftsman_T012_lib import *
m = np.ones(3); LAG = 3*np.pi/np.sqrt(2)
def state(xi, a, gam, lam=None):
    """xi in C^2 (mass-normalised Jacobi), velocity xi' = a xi + gam*eta, eta=(-conj xi2, conj xi1): L=0 automatically."""
    xi = np.asarray(xi, complex); n = np.sqrt(np.sum(np.abs(xi)**2)); xi = xi/n
    eta = np.array([-np.conj(xi[1]), np.conj(xi[0])]); dxi = a*xi+gam*eta
    def cart(z):
        r12 = np.sqrt(2)*z[0]; R = np.sqrt(1.5)*z[1]     # q2-q1, q3-(q1+q2)/2
        q3 = 2*R/3; q1 = -R/3-r12/2; q2 = -R/3+r12/2
        return np.array([q1.real, q1.imag, q2.real, q2.imag, q3.real, q3.imag])
    x = np.concatenate([cart(xi), cart(dxi)])
    if lam is not None:
        E, K, U = energy(x, m); x[6:] *= np.sqrt(lam*U/K)
        E = energy(x, m)[0]                      # rescale to E = -1 (q -> |E| q, v -> v/sqrt|E|): then gap* = gap
        x[:6] *= abs(E); x[6:] /= np.sqrt(abs(E))
    return x
def gap_of(x):
    E = energy(x, m)[0]
    if E >= 0: return -1.0
    out, rm = gap_batch(x[None, :], m, h=0.02, tmax=12.)
    return out[0]*abs(E)**1.5 if out[0] > 0 else -1.0
if __name__ == "__main__":
    seed = int(sys.argv[1]); n = int(sys.argv[2]); rng = np.random.default_rng(seed)
    t0 = time.time(); X = np.zeros((n, 12)); PAR = np.zeros((n, 8))
    for i in range(n):
        z = rng.normal(size=4); xi = np.array([z[0]+1j*z[1], z[2]+1j*z[3]]); d = rng.normal(size=3); d /= np.linalg.norm(d)
        lam = rng.uniform(0.0, 1.0)
        X[i] = state(xi, d[0], d[1]+1j*d[2], lam); PAR[i] = [z[0], z[1], z[2], z[3], d[0], d[1], d[2], lam]
    Es = np.array([energy(x, m)[0] for x in X]); Ls = np.array([angmom(x, m) for x in X])
    out, rm = gap_batch(X, m, h=0.02, tmax=12.); g = np.where(out > 0, out*np.abs(Es)**1.5, np.nan)
    print(f"seed {seed}: {n} samples in {time.time()-t0:.0f}s; max|L|={np.abs(Ls).max():.1e}; failures {(out<=0).sum()}; "
          f"max|E+1|={np.abs(Es+1).max():.1e}; mean gap* {np.nanmean(g):.4f}; quantiles 50/90/99/99.9/max: {np.round(np.nanquantile(g,[.5,.9,.99,.999,1]),4)}", flush=True)
    print(f"   count above 6.0: {(g>6.0).sum()}, above 6.5: {(g>6.5).sum()}, above LAG={LAG:.4f}: {(g>LAG).sum()}", flush=True)
    np.save(f'craftsman_T012_search_{seed}.npy', np.column_stack([PAR, g, rm]))
    # polish the best 12 by Nelder-Mead in the 8 raw parameters (scale and rotation are flat directions)
    def obj(p):
        if not (0 < p[7] < 1): return 0.0
        return -gap_of(state([p[0]+1j*p[1], p[2]+1j*p[3]], p[4], p[5]+1j*p[6], p[7]))
    for i in np.argsort(-np.nan_to_num(g))[:12]:
        r = minimize(obj, PAR[i], method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12, maxiter=6000, maxfev=6000))
        p = r.x; x = state([p[0]+1j*p[1], p[2]+1j*p[3]], p[4], p[5]+1j*p[6], p[7])
        xi = np.array([p[0]+1j*p[1], p[2]+1j*p[3]]); xi /= np.linalg.norm(xi); v3 = 2*np.imag(np.conj(xi[0])*xi[1])
        print(f"   start {g[i]:.5f} -> polished {-r.fun:.6f}  (polished - LAG = {-r.fun-LAG:+.2e}); K/U={p[7]:.5f}, |normalised area| at the sample point={abs(v3):.5f}, a/|d|={p[4]/np.linalg.norm(p[4:7]):+.4f}", flush=True)
