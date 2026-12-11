"""SKEPTIC T022: the three 'stable' class-II orbits again, now REFINED to a periodic orbit (the catalogue's initial condition closes
only to 2e-7..6e-7, and the indices come from traces of a matrix with |M| ~ 1e3, so the closure error is not obviously harmless).
Newton with the CRAFTSMAN's corrector (craftsman_T013_lib.newton: fixed energy, phase conditions), then indices at h and h/2."""
import numpy as np, sys, os, time
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T013_census as CE, craftsman_T013_census_analysis as CA
good, bad = CA.load('liao'); rows = {j[0]: j for j in CE.jobs('liao')}
m = np.ones(3)
for name in sys.argv[1:]:
    o = [o for o in good if o['key'] == name][0]
    key, m3, vx, vy, T, meta = rows[name]; x = CE.ic(vx, vy, m3); h = o['h']
    E0 = L3.energy(x, m)
    xe, M, V, quad, info = L3.flowvar(x, m, T, h); a, b = L3.indices(M)
    print('%s catalogue: closure %.2e  a=%.8f b=%.8f  |M|=%.1e  L=%.1e' % (name, np.linalg.norm(xe-x), a.real, b.real, np.abs(M).max(), L3.angmom(x, m)), flush=True)
    t0 = time.time()
    x1, T1, res, aux = L3.newton(x, T, 0.0, m, h, E0, tol=3e-11, itmax=8)
    xe, M, V, quad, info = aux; a, b = L3.indices(M)
    print('   refined (h=%.2e): closure %.2e  |dx|=%.2e  dT=%.2e  a=%+.8f%+.0ei b=%+.8f%+.0ei  rmin=%.2e  (%.0fs)' % (h, res, np.linalg.norm(x1-x), T1-T, a.real, a.imag, b.real, b.imag, info[0], time.time()-t0), flush=True)
    xe, M, V, quad, info = L3.flowvar(x1, m, T1, h/2); a2, b2 = L3.indices(M)
    ev = np.linalg.eigvals(M); 
    print('   same orbit at h/2: closure %.2e  a=%+.8f%+.0ei b=%+.8f%+.0ei   max|eigenvalue|=%.6f  cat=%s' % (np.linalg.norm(xe-x1), a2.real, a2.imag, b2.real, b2.imag, np.abs(ev).max(), CA.cat3(dict(a=[a2.real, a2.imag], b=[b2.real, b2.imag]))), flush=True)
    np.save(os.path.join(here, 'skeptic_T022_refined_%s.npy' % name.replace('.', '')), np.concatenate([x1, [T1]]))
