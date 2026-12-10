# HERETIC T011: (LA) does the full-depth residue Y=Y_m mod 3^m localize the total length S=S_m?
# rho(x,s) = P(S=s|Y=x)/P(S=s) = joint density of (Y,S) wrt product of marginals.
# Lemma: E_s int_{g_{m,s}>t} g_{m,s} = P(f(Y) rho(Y,S) > t) <= P(f(Y)>t/M) + P(rho(Y,S)>M).
# Baseline 'indep': G'(x,s) ~ Poisson(C(s-1,m-1) f(x)/3^m) independent (same lambda, no coupling).
# Also: check monotonicity G(x,s) <= G(x,s+2) (exact lemma) and the tilted laws f^{(p)} tails.
import numpy as np, sys
from math import comb
sys.path.insert(0, '.')
from heretic_T011_decouple import build, fm, U
rng = np.random.default_rng(1)
def stats(G, m, smax):
    s = np.arange(smax+1); w = 0.5**s
    J = G * w                         # joint weights P(Y=x,S=s) (up to truncation)
    PY = J.sum(1); PS = J.sum(0); tot = J.sum()
    J = J/tot; PY = PY/tot; PS = PS/tot
    ok = PY > 0
    cond = np.zeros_like(J); cond[ok] = J[ok]/PY[ok,None]
    mean = cond @ s; var = cond @ (s*s) - mean**2
    EvarRatio = (PY*var).sum() / ((PS*s*s).sum() - (PS*s).sum()**2)
    rho = np.where(PS[None,:]>0, cond/np.where(PS>0,PS,1)[None,:], 0)
    out = [EvarRatio]
    for M in (2, 4, 8):
        out.append(J[rho > M].sum())
    return out
if __name__ == "__main__":
    print("m  | E Var(S|Y)/Var(S)  P(rho>2) P(rho>4) P(rho>8) | same for Poisson-independent baseline | monotone G(x,s)<=G(x,s+2)")
    for m in range(6, int(sys.argv[1])+1):
        smax = int(2*m + 3.2*np.sqrt(2*m)) + 2
        G = build(m, smax); f = fm(m)
        mono = bool(np.all(G[:, :-2] <= G[:, 2:] + 1e-9))
        lam = np.array([comb(s-1, m-1) if s >= m else 0 for s in range(smax+1)], float)/3**m
        Gb = rng.poisson(np.outer(f, lam)).astype(float)
        a = stats(G, m, smax); b = stats(Gb, m, smax)
        print(f"{m:2d} | {a[0]:.3f}  {a[1]:.4f} {a[2]:.4f} {a[3]:.4f} | {b[0]:.3f}  {b[1]:.4f} {b[2]:.4f} {b[3]:.4f} | {mono}", flush=True)
