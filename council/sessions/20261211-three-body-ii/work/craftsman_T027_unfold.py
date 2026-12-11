"""CRAFTSMAN T027: what happens to the tumbling triple point when (H0) fails.  For three different masses a periodic orbit of the
I.B_1 type has NO L-reversing symmetry, and its periodic member (theta = 0) has L = delta != 0 (the eight keeps L = 0 for all masses:
mirror + half-period symmetry).  Leading-order return map (HERETIC T025 (b)) with rho(mu) = frakB (mu - delta e_3):
  linearisation at the planar orbit mu = t e_3 on the transverse momenta:  det(A-1) = (t b_1 - chi (t-delta)) (t b_2 - chi (t-delta)),
so the planar family should carry TWO separate branch points (vertical multiplier +1), at
        L_i = chi delta / (chi - b_i),   i.e. exactly where  theta(L) = b_i L,
instead of one triple point at L = 0.  Test: planar continuation of the three-mass orbit from the periodic member (theta = 0) through
the L = 0 member, vertical index c (c = 2 <=> vertical multiplier +1) from craftsman_T013_lib."""
import numpy as np, sys, os, csv, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_lib3 as L, craftsman_T027_threemass as TM, craftsman_T013_lib as L3
from scipy.optimize import brentq
eq = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2017_equal_mass.csv')))}
key = sys.argv[1]; m1 = tuple(float(u) for u in sys.argv[2].split(',')); r = eq[key]; h = 0.005
z = L.euler_ic(float(r['v1']), float(r['v2'])); T = float(r['T'])
# reference tensor at equal masses
zb, Tb, res, M0 = L.newton(z, T, [0, 0, 1], 0.0, np.ones(3), L.energy(z, np.ones(3)), h=h); Bt, taus, Y, bres = L.tensor(zb, np.ones(3), M0)
sE0 = np.sqrt(abs(L.energy(zb, np.ones(3)))); w0 = np.linalg.eigvalsh(0.5*(Bt[:2, :2]+Bt[:2, :2].T))/sE0; chi0 = Bt[2, 2]/sE0
print(f"{key} at equal masses: b* = {w0}, chi* = {chi0:.6f}")
z, T = TM.continue_masses(z, T, (1, 1, 1), m1, nsteps=10, h=h); m = np.array(m1); E0 = L.energy(z, m); sE = np.sqrt(abs(E0))
delta = L.angmom(z, m)[2]*sE
ze, M, info = L.flow(z, m, T, h); Bt, taus, Y, bres = L.tensor(z, m, M); w = np.linalg.eigvalsh(0.5*(Bt[:2, :2]+Bt[:2, :2].T))/sE; chi = Bt[2, 2]/sE
print(f"masses {m1}: periodic member T*={T*abs(E0)**1.5:.8f}, L* = delta = {delta:+.6e};  tensor there (least squares, residual {bres:.1e}): b* = {w}, chi* = {chi:.6f}")
pred = [chi*delta/(chi-b) for b in w]; pred0 = [chi0*delta/(chi0-b) for b in w0]
print(f"predicted branch points L*_i = chi delta/(chi-b_i): {pred}  (with the equal-mass tensor: {pred0});  L=0 member at theta = {-chi*delta:+.6e}")
x = np.concatenate([z[:9].reshape(3, 3)[:, :2].ravel(), z[9:].reshape(3, 3)[:, :2].ravel()])
th_end = -chi*delta; ths = np.linspace(0.4*th_end*(-1), 1.4*th_end, 37)       # from beyond the periodic member to beyond the L = 0 member
recs = []; xc, Tc = x.copy(), T
# go from theta = 0 outwards in both directions
for seq in (sorted([t for t in ths if t*th_end >= 0], key=abs), sorted([t for t in ths if t*th_end < 0], key=abs)):
    xc, Tc = x.copy(), T
    for th in seq:
        xc, Tc, resid, aux = L3.newton(xc, Tc, th, m, h=h, E0=E0, tol=1e-12)
        S = L3.summary(xc, Tc, th, m, aux); recs.append((S['Ls'], th, S['c'].real, S['a'].real, S['b'].real, resid))
recs.sort(); A = np.array(recs)
print(' L*/delta    theta/(chi delta)   2-c            (2-c)/pred_formula      [pred formula = (t b1 - chi(t-d))(t b2 - chi(t-d)) / |E| in * units]')
for Ls, th, c, a, b, resid in recs:
    f = (Ls*w[0]-chi*(Ls-delta))*(Ls*w[1]-chi*(Ls-delta))
    print('  %+.4f     %+.4f          %+.4e     %8.4f   (closure %.0e)' % (Ls/delta, th/(chi*delta), 2-c, (2-c)/f if f != 0 else np.nan, resid))
s = np.sign(2-A[:, 2]); zc = []
for k in range(1, len(A)):
    if s[k] != s[k-1]:
        t = A[k-1, 0]+(A[k, 0]-A[k-1, 0])*(2-A[k-1, 2])/((2-A[k-1, 2])-(2-A[k, 2])); zc.append(t)
print('measured zeros of 2-c at L* =', zc, ' = delta x', [t/delta for t in zc], ';  predicted delta x', [p/delta for p in pred], ' (equal-mass tensor: delta x', [p/delta for p in pred0], ')')
