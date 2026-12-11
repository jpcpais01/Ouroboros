"""CRAFTSMAN T027: the tumbling law on L = 0 periodic orbits with THREE DIFFERENT masses (no symmetry at all: HERETIC's request, T025).
A catalogue orbit (masses (1,1,m3), Euler initial condition) is continued in the masses to (m1, 1, m3') by Newton at theta = 0 in small
steps (energy refixed at each step), then craftsman_T027_tumble.test is applied.  The result has no reversor, no choreography, no isosceles
symmetry; that it is asymmetric is checked by the asymmetry of its three mass shares and of the shape (min distances of the 3 pairs)."""
import numpy as np, sys, os, json, csv
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_lib3 as L, craftsman_T027_tumble as TT
def continue_masses(z, T, m0, m1, nsteps=40, h=0.005):
    m0 = np.asarray(m0, float); m1 = np.asarray(m1, float); s = 0.0; ds = 1.0/nsteps
    while s < 1-1e-12:
        s2 = min(1.0, s+ds); m = m0+(m1-m0)*s2
        C = L.comrows(m); zt = z.copy()                              # recentre for the new masses
        for c in range(3):
            zt[c:9:3] -= (m@zt[c:9:3])/m.sum(); zt[9+c::3] -= (m@zt[9+c::3])/m.sum()
        E0 = L.energy(zt, m)
        try: zn, Tn, res, M = L.newton(zt, T, [0, 0, 1], 0.0, m, E0, h=h, tol=1e-11, itmax=10)
        except RuntimeError: res = np.inf
        if not res < 1e-8:
            ds *= 0.5
            if ds < 1e-4: raise RuntimeError('mass continuation stuck at s=%.4f' % s)
            continue
        z, T, s = zn, Tn, s2
    return z, T
if __name__ == '__main__':
    eq = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2017_equal_mass.csv')))}
    un = {f"{r['m3']}:{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2018_unequal_mass.csv')))}
    jobs = [('I.A_1', eq, (1, 1, 1), (1.02, 1.0, 0.97)), ('I.B_1', eq, (1, 1, 1), (1.1, 1.0, 0.85)), ('I.A_3', eq, (1, 1, 1), (0.9, 1.0, 1.2)),
            ('0.5:I.A_1', un, (1, 1, 0.5), (1.2, 1.0, 0.6)), ('2:I.A_1', un, (1, 1, 2), (0.8, 1.0, 1.7)), ('0.75:I.B_1', un, (1, 1, 0.75), (1.15, 1.0, 0.7))]
    out = open(os.path.join(here, 'craftsman_T027_threemass.jsonl'), 'a')
    for key, cat, m0, m1 in jobs:
        if key not in cat: print(key, 'not in catalogue'); continue
        r = cat[key]; m0 = np.array(m0, float); z = L.euler_ic(float(r['v1']), float(r['v2']), m0[2]); T = float(r['T'])
        try: z, T = continue_masses(z, T, m0, m1)
        except RuntimeError as e: print(key, '->', m1, 'FAILED:', e, flush=True); continue
        m = np.array(m1, float); q = z[:9].reshape(3, 3); v = z[9:].reshape(3, 3)
        print(f"\n{key} continued to masses {m1}: T = {T:.8f}, |J| = {np.linalg.norm(L.angmom(z, m)):.1e}, kinetic shares at t=0: {np.round(0.5*m*np.sum(v*v, 1)/(0.5*np.sum(m[:, None]*v*v)), 4)}", flush=True)
        o = TT.test(f"{key}->{m1}", z, T, m, verbose=True)
        print('   T*=%.8f closure %.0e sympl %.0e H1=det(1-P_red)=%.4g H2=%.3g planar-stable=%s |frakB asym|=%.0e in-plane/normal coupling %.1e' % (
            o['Ts'], o['res'], o['sympl'], o['H1'], o['H2'], o['planar_stable'], o['asym'], max(abs(o['Bfull'][0][2]), abs(o['Bfull'][1][2]))), flush=True)
        out.write(json.dumps(o, default=float)+'\n'); out.flush()
