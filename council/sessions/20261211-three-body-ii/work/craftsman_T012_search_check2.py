"""CRAFTSMAN T012 (b3) check 2: are the tiny positive excesses (<= 3.3e-9) at polished maxima with K/U -> 1 real?
Re-polish the best sample of seeds 1 and 4 and re-evaluate the polished point with smaller integration steps."""
import numpy as np
from scipy.optimize import minimize
import craftsman_T012_search as S
from craftsman_T012_lib import *
m = np.ones(3); LAG = S.LAG
def gap_h(p, h):
    x = S.state([p[0]+1j*p[1], p[2]+1j*p[3]], p[4], p[5]+1j*p[6], p[7])
    out, rm = gap_batch(x[None, :], m, h=h, tmax=12.); return out[0], rm[0]
for seed, rank in [(4, 0), (1, 3), (1, 0)]:
    D = np.load(f'craftsman_T012_search_{seed}.npy'); g = D[:, 8]; i = np.argsort(-np.nan_to_num(g))[rank]; P0 = D[i, :8]
    obj = lambda p: 0.0 if not (0 < p[7] < 1) else -gap_h(p, 0.02)[0]
    r = minimize(obj, P0, method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12, maxiter=6000, maxfev=6000))
    print(f"seed {seed} rank {rank}: start {g[i]:.5f}; polished (h0=0.02) - LAG = {-r.fun-LAG:+.3e}; 1-K/U = {1-r.x[7]:.3e}")
    for h in [0.02, 0.01, 0.005, 0.0025, 0.00125]:
        v, rm = gap_h(r.x, h); print(f"      h0={h}: gap*-LAG = {v-LAG:+.3e}   (closest pair distance on the arc {rm:.2e})")
print("\n-- the energy of a state with K/U -> 1 is a difference of two numbers ~1e6: E = -1 only to ~1e-10.")
print("-- re-measure E at mid-arc (t=3.3 after the sample point, where K << U) and rescale: gap* = gap |E_mid|^{3/2}")
for seed, rank in [(4, 0), (1, 3), (1, 0), (4, 2), (3, 4), (1, 5)]:
    D = np.load(f'craftsman_T012_search_{seed}.npy'); g = D[:, 8]; i = np.argsort(-np.nan_to_num(g))[rank]; P0 = D[i, :8]
    obj = lambda p: 0.0 if not (0 < p[7] < 1) else -gap_h(p, 0.02)[0]
    r = minimize(obj, P0, method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12, maxiter=6000, maxfev=6000)); p = r.x
    x = S.state([p[0]+1j*p[1], p[2]+1j*p[3]], p[4], p[5]+1j*p[6], p[7])
    res = []
    for h in [0.01, 0.0025]:
        out, rm = gap_batch(x[None, :], m, h=h, tmax=12.)
        # which direction is the long one?
        tf = first_zero(x, m, h, 12.)[0]; xb = x.copy(); xb[6:] *= -1; tb = first_zero(xb, m, h, 12.)[0]
        xm = flow(x, m, 3.3, h) if tf > tb else flow(xb, m, 3.3, h)
        Em = energy(xm, m)[0]; res.append((out[0]*abs(Em)**1.5-LAG, Em+1, tf, tb))
    print(f"seed {seed} rank {rank}: raw excess {-r.fun-LAG:+.3e}; E_mid+1 = {res[0][1]:+.3e}; corrected gap*-LAG = {res[0][0]:+.3e} (h0=0.01), {res[1][0]:+.3e} (h0=0.0025); legs t+={res[0][2]:.3e}, t-={res[0][3]:.3e}")
