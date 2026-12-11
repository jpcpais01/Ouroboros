"""SKEPTIC T022: the three class-II orbits that the T017 census calls robustly stable (II.C_142, II.C_150, II.C_164), all with
rho = rmin|E| < 1e-3.  Step-halving test with the CRAFTSMAN's own integrator (craftsman_T013_lib.flowvar), exactly as in his
craftsman_T018_bias_stepcheck.py: indices (a,b) at h0, h0/2, h0/4.  One confirmed case kills 'no stable class II' as a law."""
import numpy as np, sys, os, time
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T013_census as CE, craftsman_T013_census_analysis as CA
good, bad = CA.load('liao'); rows = {j[0]: j for j in CE.jobs('liao')}
m = np.ones(3)
for name in sys.argv[1:]:
    o = [o for o in good if o['key'] == name][0]
    key, m3, vx, vy, T, meta = rows[name]; x = CE.ic(vx, vy, m3)
    print('%s  T*=%.3f  rmin=%.2e  census: a=%.8f b=%.8f (h0=%.3e)' % (name, o['Ts'], o['rmin'], o['a'][0], o['b'][0], o['h']), flush=True)
    for h in (o['h'], o['h']/2, o['h']/4):
        t0 = time.time(); xe, M, V, quad, info = L3.flowvar(x, m, T, h); a, b = L3.indices(M)
        J = np.block([[np.zeros((6, 6)), np.eye(6)], [-np.eye(6), np.zeros((6, 6))]])
        clo = np.linalg.norm(xe-x)
        print('   h=%.3e  a=%+.9f%+.1ei  b=%+.9f%+.1ei  closure |x(T)-x(0)|=%.2e  cat=%s  (%.0fs)' % (h, a.real, a.imag, b.real, b.imag, clo, CA.cat3(dict(a=[a.real, a.imag], b=[b.real, b.imag])), time.time()-t0), flush=True)
