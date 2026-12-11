"""CRAFTSMAN T012 (b3) final polish table: the 12 best samples of each of the 4 seeds, Nelder-Mead polished, with the
energy re-measured at mid-arc (t=3.3 from the sample point along the long leg) so that gap* = gap |E|^{3/2} is good to ~1e-13."""
import numpy as np
from scipy.optimize import minimize
import craftsman_T012_search as S
from craftsman_T012_lib import *
m = np.ones(3); LAG = S.LAG
def X(p): return S.state([p[0]+1j*p[1], p[2]+1j*p[3]], p[4], p[5]+1j*p[6], p[7])
def gap_raw(p, h=0.02): return gap_batch(X(p)[None, :], m, h=h, tmax=12.)[0][0]
def gap_corr(p, h=0.01):
    x = X(p); tf = first_zero(x, m, h, 12.)[0]; xb = x.copy(); xb[6:] *= -1; tb = first_zero(xb, m, h, 12.)[0]
    xm = flow(x if tf > tb else xb, m, min(3.3, 0.5*max(tf, tb)), h); Em = energy(xm, m)[0]
    return (tf+tb)*abs(Em)**1.5, min(tf, tb), Em
worst = -9; allv = []
for seed in [1, 2, 3, 4]:
    D = np.load(f'craftsman_T012_search_{seed}.npy'); g = D[:, 8]
    for rank, i in enumerate(np.argsort(-np.nan_to_num(g))[:12]):
        r = minimize(lambda p: 0.0 if not (0 < p[7] < 1) else -gap_raw(p), D[i, :8], method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12, maxiter=6000, maxfev=6000))
        v, tshort, Em = gap_corr(r.x); allv.append(v-LAG); worst = max(worst, v-LAG)
        print(f"seed {seed} #{rank:2d}: sample {g[i]:.5f} -> polished, corrected gap* - LAG = {v-LAG:+.3e}   (short leg {tshort:.2e}, 1-K/U at sample point {1-r.x[7]:.2e})", flush=True)
allv = np.array(allv)
print(f"48 polished maxima: max (gap*-LAG) = {allv.max():+.3e}; number > 0: {(allv>0).sum()}; number within 1e-6 of LAG: {(np.abs(allv)<1e-6).sum()}")
