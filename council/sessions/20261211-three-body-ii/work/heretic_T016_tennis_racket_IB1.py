r"""HERETIC T016: the tennis-racket test of heretic_T016_tennis_racket.py on a second orbit, Li-Liao I.B_1
(T = 14.894, n_raw = 16; no choreography symmetry), to see that the rigid-body law is not an artefact of the eight's symmetry.
usage: python3 heretic_T016_tennis_racket_IB1.py
"""
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import heretic_T016_eight_tensor as et
import heretic_T016_tennis_racket as tr
np.set_printoptions(precision=5, suppress=True, linewidth=160)
a, b, T = 0.4644451728, 0.3960600146, 14.8943051743
import csv
for r in csv.DictReader(open('council/sessions/20261210-three-body/work/data/liao2017_equal_mass.csv')):
    if r['cls'] == 'I.B' and r['n'] == '1': a, b, T = float(r['v1']), float(r['v2']), float(r['T'])
x = np.array([-1, 0, 0, 1, 0, 0, 0, 0, 0, a, b, 0, a, b, 0, -2*a, -2*b, 0], float)
x0 = et.flow(x, 0.0137*T)
BB, Ys, M, clo, res = et.tensor(x0, T)
E = et.energy(x0)
print("I.B_1: closure %.1e, E = %.8f, lstsq residuals %s" % (clo, E, np.array(res)))
print("tumbling tensor BB:\n", BB, "\nasymmetry %.1e" % (np.linalg.norm(BB-BB.T)/np.linalg.norm(BB)))
BB = 0.5*(BB+BB.T); w, V = np.linalg.eigh(BB)
print("principal values", w, " scale-invariant", w/abs(E)**0.5, "\naxes (columns)\n", V)
rate = np.sqrt((w[2]-w[1])*(w[1]-w[0])); Jmag = 0.035/rate
print("middle-axis rate per unit |J|: %.4f ; using |J| = %.5f" % (rate, Jmag))
tr.Ys = Ys
unit = lambda v: v/np.linalg.norm(v)
tr.run(unit(V[:, 2] + 0.15*V[:, 1] + 0.10*V[:, 0]), Jmag, 60, x0, T, BB, "I.B_1 near the axis of largest value")
js, pj = tr.run(unit(V[:, 1] + 0.03*V[:, 2] + 0.02*V[:, 0]), Jmag, 240, x0, T, BB, "I.B_1 near the MIDDLE axis")
print("\ncomponent of j along the middle axis, every 20 periods:\n", (js @ V[:, 1]/Jmag)[::20])
