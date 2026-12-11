"""CRAFTSMAN T027: why the eight keeps L = 0 for ALL masses while I.B_1 does not.  Test of the symmetry
      q_i(t + T/2) = S q_i(t)   (S a reflection of the plane; no relabelling, no time reversal),
which reverses L and exists for any masses.  For each orbit continued to three different masses (theta = 0): best reflection S fitted
to positions at t = 0 and T/2, residual on positions and velocities, and |L|."""
import numpy as np, sys, os, csv
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_lib3 as L, craftsman_T027_threemass as TM
eq = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2017_equal_mass.csv')))}
for key in ('I.A_1', 'I.B_1'):
    r = eq[key]
    for m1 in ((1, 1, 1), (1.0, 1.0, 0.95), (1.02, 1.0, 0.97)):
        z = L.euler_ic(float(r['v1']), float(r['v2'])); T = float(r['T']); m = np.array(m1, float)
        if m1 != (1, 1, 1): z, T = TM.continue_masses(z, T, (1, 1, 1), m1, nsteps=10)
        zh = L.flow(z, m, T/2, 0.005, tan=False)[0]
        q0 = z[:9].reshape(3, 3)[:, :2]; q1 = zh[:9].reshape(3, 3)[:, :2]; v0 = z[9:].reshape(3, 3)[:, :2]; v1 = zh[9:].reshape(3, 3)[:, :2]
        best = min(((np.linalg.norm(q0@np.array([[np.cos(2*a), np.sin(2*a)], [np.sin(2*a), -np.cos(2*a)]])-q1), a) for a in np.linspace(0, np.pi, 20001)))
        from scipy.optimize import minimize_scalar
        Sf = lambda a: np.array([[np.cos(2*a), np.sin(2*a)], [np.sin(2*a), -np.cos(2*a)]])
        a = minimize_scalar(lambda a: np.linalg.norm(q0@Sf(a)-q1)**2+np.linalg.norm(v0@Sf(a)-v1)**2, bounds=(best[1]-1e-3, best[1]+1e-3), method='bounded', options=dict(xatol=1e-15)).x
        S = np.array([[np.cos(2*a), np.sin(2*a)], [np.sin(2*a), -np.cos(2*a)]])
        print(f"{key} masses {m1}: |L| = {abs(L.angmom(z, m)[2]):.2e};  best reflection axis at {np.degrees(a):.3f} deg: |S q(0) - q(T/2)| = {np.linalg.norm(q0@S-q1):.2e}, |S v(0) - v(T/2)| = {np.linalg.norm(v0@S-v1):.2e};"
              f"  point reflection instead: |-q(0) - q(T/2)| = {np.linalg.norm(q0+q1):.2e}", flush=True)
