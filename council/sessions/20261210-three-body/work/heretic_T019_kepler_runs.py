# HERETIC T019 (C): the hierarchical-Kepler run law.  A turn run is a binary {x,y} winding while the third body makes
# one excursion.  Energy additivity of two Kepler laws at |E|=1 (binary of unit masses: K_b = pi/2 per revolution,
# two syzygies per revolution; outer body around the pair: K_out = 2 pi/sqrt3) gives the duration of an episode
# containing k syzygies of the binary:
#     F(k)^{2/3} = (pi k/4)^{2/3} + (2 pi/sqrt3)^{2/3}         (|E_b| + |E_out| = |E|)
# Law tested: digit cost c(a) = c1 + F(a+delta) - F(1+delta)  (marginal cost of a turn = F'), plus optional parity term.
import numpy as np
from heretic_T019_common import *
Kb, Ko = np.pi/4, 2*np.pi/np.sqrt(3)
def F(k, Ko=Ko): return ((Kb*k)**(2/3) + Ko**(2/3))**1.5
def feats(data):
    out = []
    for r in data:
        d = digits(r['s'])
        if d is None: out.append(None); continue
        out.append([a for a, p in d])
    return out
def design(D, delta=0.0, Ko_=Ko, parity=False):
    X = []
    for ds in D:
        P = len(ds); g = sum(F(a+delta, Ko_)-F(1+delta, Ko_) for a in ds)
        row = [P, g]
        if parity: row.append(sum(1 for a in ds if a >= 2 and a % 2 == 1))
        X.append(row)
    return np.array(X, float)
def rel_rms(X, c, y): e = (X@c - y)/y; return np.sqrt(np.mean(e**2))*100, np.median(e)*100
def fit(X, y, fixed_g=True):
    if fixed_g:   # coefficient of the Kepler term fixed to 1: only c1 (and parity) fitted
        Xf = np.delete(X, 1, axis=1); c, *_ = np.linalg.lstsq(Xf, y - X[:, 1], rcond=None); return np.insert(c, 1, 1.0)
    c, *_ = np.linalg.lstsq(X, y, rcond=None); return c
def main():
    eu = [r for r in load_euler() if r['nst'] == 0]; li = load_liao()
    De = feats(eu); Dl = feats(li)
    eu = [r for r, d in zip(eu, De) if d]; De = [d for d in De if d]
    li = [r for r, d in zip(li, Dl) if d]; Dl = [d for d in Dl if d]
    ye = np.array([r['Ts'] for r in eu]); yl = np.array([r['Ts'] for r in li])
    print(f'Euler stutter-free with P>0: {len(eu)};  Li-Liao: {len(li)}')
    def PRX(D): return np.array([[len(ds), sum(a-1 for a in ds)] for ds in D], float)
    for nm, (Xtr, ytr, Xte, yte) in {'two-cost aP+bR': (PRX(Dl), yl, PRX(De), ye)}.items():
        c, *_ = np.linalg.lstsq(Xtr, ytr, rcond=None)
        print(f'{nm:52s} fit Li-Liao {c.round(4)}: LL {rel_rms(Xtr,c,ytr)[0]:.2f}%  -> Euler held-out {rel_rms(Xte,c,yte)[0]:.2f}% (median {rel_rms(Xte,c,yte)[1]:+.2f}%)')
        c, *_ = np.linalg.lstsq(Xte, yte, rcond=None); print(f'{"   refit on Euler":52s} {c.round(4)}: Euler {rel_rms(Xte,c,yte)[0]:.2f}%')
    print('Kepler run law c(a) = c1 + F(a+delta) - F(1+delta), Kepler coefficient FIXED = 1 (only c1 fitted):')
    for delta in [-0.5, 0.0, 0.5, 1.0]:
        Xl, Xe = design(Dl, delta), design(De, delta)
        c = fit(Xl, yl); ce = fit(Xe, ye)
        print(f'  delta={delta:+.1f}: fit LL c1={c[0]:.4f}  LL {rel_rms(Xl,c,yl)[0]:.2f}% -> Euler held-out {rel_rms(Xe,c,ye)[0]:.2f}% (med {rel_rms(Xe,c,ye)[1]:+.2f}%) | fit Euler c1={ce[0]:.4f} Euler {rel_rms(Xe,ce,ye)[0]:.2f}% -> LL {rel_rms(Xl,ce,yl)[0]:.2f}%')
    print('free coefficient on the Kepler term (2 params: c1, g):')
    for delta in [0.0]:
        Xl, Xe = design(Dl, delta), design(De, delta)
        c = fit(Xl, yl, False); ce = fit(Xe, ye, False)
        print(f'  delta={delta:+.1f}: LL fit {c.round(4)} {rel_rms(Xl,c,yl)[0]:.2f}% -> Euler {rel_rms(Xe,c,ye)[0]:.2f}% | Euler fit {ce.round(4)} {rel_rms(Xe,ce,ye)[0]:.2f}% -> LL {rel_rms(Xl,ce,yl)[0]:.2f}%')
    print('with parity term eps * #(digits a>=2 odd)  [Kepler coefficient fixed = 1]:')
    Xl, Xe = design(Dl, 0, parity=True), design(De, 0, parity=True)
    ce = fit(Xe, ye); print(f'  Euler fit c1={ce[0]:.4f} eps={ce[2]:+.4f}: Euler {rel_rms(Xe,ce,ye)[0]:.2f}% -> LL {rel_rms(Xl,ce,yl)[0]:.2f}%')
    c = fit(Xl, yl); print(f'  LL fit c1={c[0]:.4f} eps={c[2]:+.4f}: LL {rel_rms(Xl,c,yl)[0]:.2f}% -> Euler {rel_rms(Xe,c,ye)[0]:.2f}%')
    # free digit costs on Euler (cap 14) for reference and comparison with c1 + F(a) - F(1)
    cap = 14
    Xd = np.array([[sum(1 for a in ds if min(a, cap) == k) for k in range(1, cap+1)] + [sum(max(a-cap, 0) for a in ds)] for ds in De], float)
    cd, *_ = np.linalg.lstsq(Xd, ye, rcond=None)
    print(f'free digit costs on Euler (cap {cap}, {cap+1} params): {rel_rms(Xd,cd,ye)[0]:.2f}%')
    print('  a   c(a) free   c1+F(a)-F(1) [c1 from Euler fit]   incr free   F(a)-F(a-1)   incr-F\'   parity')
    c0 = fit(design(De, 0), ye)[0]
    for a in range(1, cap+1):
        inc = cd[a-1]-cd[a-2] if a > 1 else np.nan; fk = F(a)-F(a-1) if a > 1 else np.nan
        print(f'  {a:2d}  {cd[a-1]:8.3f}   {c0+F(a)-F(1):8.3f}       {inc:8.3f}   {fk:8.3f}   {inc-fk:+.3f}   {"to odd" if a%2 else "to even"}')
    print(f'  tail per unit beyond {cap}: free {cd[-1]:.3f};  F slope at k={cap+5}: {F(cap+6)-F(cap+5):.3f};  floor pi/4 = {np.pi/4:.3f}')
    # by band of the maximal digit: residual of the fixed-shape law vs two-cost law
    Xe0 = design(De, 0); ce0 = fit(Xe0, ye); e0 = (Xe0@ce0-ye)/ye
    cpr, *_ = np.linalg.lstsq(PRX(De), ye, rcond=None); e1 = (PRX(De)@cpr-ye)/ye
    amax = np.array([max(ds) for ds in De])
    print('rel rms by a_max band   [two-cost refit on Euler | Kepler run law, 1 param]:')
    for lo, hi in [(1, 3), (3, 5), (5, 8), (8, 12), (12, 40)]:
        m = (amax >= lo) & (amax < hi); print(f'  a_max in [{lo},{hi}) N={m.sum():5d}:  {np.sqrt(np.mean(e1[m]**2))*100:5.2f}%  |  {np.sqrt(np.mean(e0[m]**2))*100:5.2f}%   mean {e1[m].mean()*100:+.2f}% | {e0[m].mean()*100:+.2f}%')
if __name__ == '__main__': main()
