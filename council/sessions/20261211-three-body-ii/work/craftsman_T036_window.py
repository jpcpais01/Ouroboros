"""CRAFTSMAN T036 (stand-behind round): kill test (b) of the gyrostat law (VISIONARY T033 par. 4, item (iv); write-up 9.8 (iv), 'untested').
Parent whose planar family is born vertically UNSTABLE at equal masses (chi is the middle principal value).  Break the reversor by m1 = 1+eps.
Leading-order model with the equal-mass tensor, delta = L* of the periodic member:
     2 - c  =  ((b1 - chi) L* + chi delta) ((b2 - chi) L* + chi delta)                       (vertical determinant along the planar family)
  => zeros at L_i = chi delta/(chi - b_i), of OPPOSITE signs, 2 - c > 0 exactly between them, and 2 - c = theta_0^2 > 0 at the L = 0 member.
Method as in craftsman_T027_unfold.py (planar continuation with craftsman_T013_lib, vertical index c); the grid in L*/delta is an argument.
usage: python3 craftsman_T036_window.py <key> <m1,m2,m3> <lo,hi,n of L/delta> [more lo,hi,n ...]"""
import numpy as np, sys, os, csv
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_lib3 as L, craftsman_T027_threemass as TM, craftsman_T013_lib as L3
eq = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2017_equal_mass.csv')))}
key = sys.argv[1]; m1 = tuple(float(u) for u in sys.argv[2].split(',')); r = eq[key]; h = float(os.environ.get('H0', 0.005))
z = L.euler_ic(float(r['v1']), float(r['v2'])); T = float(r['T'])
zb, Tb, res, M0 = L.newton(z, T, [0, 0, 1], 0.0, np.ones(3), L.energy(z, np.ones(3)), h=h); Bt, taus, Y, bres = L.tensor(zb, np.ones(3), M0)
sE0 = np.sqrt(abs(L.energy(zb, np.ones(3)))); w0 = np.linalg.eigvalsh(0.5*(Bt[:2, :2]+Bt[:2, :2].T))/sE0; chi0 = Bt[2, 2]/sE0
print(f"{key} at equal masses (h = {h}): b* = {w0}, chi* = {chi0:.6f};  (1-b1/chi)(1-b2/chi) = {(1-w0[0]/chi0)*(1-w0[1]/chi0):+.5f}  (negative: planar family born vertically unstable)", flush=True)
z, T = TM.continue_masses(z, T, (1, 1, 1), m1, nsteps=10, h=h); m = np.array(m1); E0 = L.energy(z, m); sE = np.sqrt(abs(E0))
delta = L.angmom(z, m)[2]*sE
x = np.concatenate([z[:9].reshape(3, 3)[:, :2].ravel(), z[9:].reshape(3, 3)[:, :2].ravel()])
x, T, resid, aux = L3.newton(x, T, 0.0, m, h=h, E0=E0, tol=1e-12); S0 = L3.summary(x, T, 0.0, m, aux); delta = S0['Ls']
pred0 = [chi0*delta/(chi0-b) for b in w0]
print(f"masses {m1}: periodic member T* = {S0['Ts']:.8f}, L* = delta = {delta:+.6e}, planar indices a = {S0['a'].real:+.5f}, b = {S0['b'].real:+.5f}, 2-c = {2-S0['c'].real:+.4e}", flush=True)
print(f"model (equal-mass tensor): zeros of 2-c at L*/delta = {[p/delta for p in pred0]};  theta_0 = -chi delta = {-chi0*delta:+.6e}, theta_0^2 = {(chi0*delta)**2:.4e}", flush=True)
model = lambda Ls: ((w0[0]-chi0)*Ls+chi0*delta)*((w0[1]-chi0)*Ls+chi0*delta)
grids = [tuple(float(u) for u in a.split(',')) for a in sys.argv[3:]]
recs = []
for lo, hi, n in grids:
    lam = np.linspace(lo, hi, int(n))                                  # target L*/delta; leading order theta = chi (L - delta)
    for seq in (sorted([l for l in lam if l >= 1], key=lambda l: abs(l-1)), sorted([l for l in lam if l < 1], key=lambda l: abs(l-1))):
        xc, Tc = x.copy(), T
        for l in seq:
            th = chi0*delta*(l-1)
            try: xc, Tc, resid, aux = L3.newton(xc, Tc, th, m, h=h, E0=E0, tol=1e-12)
            except Exception as e: print('   Newton failed at L/delta target', l, e, flush=True); break
            S = L3.summary(xc, Tc, th, m, aux); recs.append((S['Ls'], th, S['c'].real, S['a'].real, S['b'].real, resid))
recs = sorted(set(recs)); A = np.array(recs)
print('   L*/delta     theta           2-c          model         ratio     a          b        closure')
for Ls, th, c, a, b, resid in recs:
    print('  %+9.4f   %+.5e   %+.4e   %+.4e   %7.4f   %+.5f   %+.5f   %.0e' % (Ls/delta, th, 2-c, model(Ls), (2-c)/model(Ls), a, b, resid))
k0 = int(np.argmin(abs(A[:, 0]))); print(f"nearest the L = 0 member: L*/delta = {A[k0, 0]/delta:+.4f}, theta = {A[k0, 1]:+.6e}, 2-c = {2-A[k0, 2]:+.4e}, theta^2 = {A[k0, 1]**2:.4e}")
s = np.sign(2-A[:, 2]); zc = []
for k in range(1, len(A)):
    if s[k] != s[k-1]: zc.append((A[k-1, 0]+(A[k, 0]-A[k-1, 0])*(2-A[k-1, 2])/((2-A[k-1, 2])-(2-A[k, 2])))/delta)
print('measured zeros of 2-c at L*/delta =', [round(float(t), 4) for t in zc], ';  model:', [round(float(p/delta), 4) for p in sorted(pred0)])
print('sign of 2-c on the grid, in order of L*/delta:', ''.join('+' if v > 0 else '-' for v in 2-A[:, 2]))
