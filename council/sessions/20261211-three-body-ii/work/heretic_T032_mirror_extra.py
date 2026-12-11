r"""HERETIC T032/T033: the 7 class-II orbits that heretic_T032_mirror.py skipped (closure of plain DOP853 between 1e-5 and
3e-4), re-run with the closure threshold relaxed to 1e-3.  The decision "no mirror" needs asymmetry >> floor; the floor
(point reflection, a true symmetry) measures what the imperfect closure does to the test."""
import csv, sys, os, numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import minimize_scalar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import heretic_T032_mirror as hm
rows = {(r['cls'], r['n']): r for r in csv.DictReader(open('council/sessions/20261210-three-body/work/data/liao2017_equal_mass.csv'))}
print("orbit T | closure | floor (point reflection) | min mirror asym at phi (deg) | verdict")
for key in [('II.A', '4'), ('II.C', '192'), ('II.C', '4'), ('II.C', '8'), ('II.C', '197'), ('II.C', '66'), ('II.C', '19')]:
    r = rows[key]; a, b, T = float(r['v1']), float(r['v2']), float(r['T'])
    P, clo = hm.cloud(a, b, T)
    tree = cKDTree(P); rms = np.sqrt((P**2).sum(1).mean()); floor = tree.query(-P)[0].mean()/rms
    grid = np.linspace(0, np.pi, 361)[:-1]; vals = np.array([hm.asym(P, tree, g, rms) for g in grid]); k = vals.argmin()
    o = minimize_scalar(lambda g: hm.asym(P, tree, g, rms), bounds=(grid[k]-0.01, grid[k]+0.01), method='bounded', options=dict(xatol=1e-7))
    print("%s_%s %.2f | %.0e | %.1e | %.2e at %.2f | %s" % (key[0], key[1], T, clo, floor, o.fun, np.degrees(o.x) % 180,
          'NO MIRROR' if o.fun > 100*max(floor, 1e-6) else ('MIRROR' if o.fun < 20*max(floor, 1e-6) else 'UNDECIDED')), flush=True)
