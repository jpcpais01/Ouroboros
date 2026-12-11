r"""HERETIC T032: are the in-plane principal axes of the tumbling tensor B symmetry axes of the orbit?

Lemma (T032): if the orbit has a symmetry whose spatial part is a reflection S of the plane (any time shift, time
reversal, permutation of equal masses), then S B S = B, so the axes of B are the mirror and its normal.  Conversely an
orbit whose trajectory SET (union of the three curves; equal masses) has no mirror line has no such symmetry, and then
no symmetry provides the in-plane axes: there the existence of the two spatial families is not a symmetry theorem.

Test, Li-Liao 2017 equal-mass orbits (Euler-configuration start, v1 = v2; all have the point-reflection reversor):
  asym(phi) = mean distance from the reflected cloud (mirror line at angle phi through the centre of mass) to the cloud,
  in units of the RMS radius; minimised over phi.  Noise floor: the same number for the point reflection x -> -x,
  which IS a symmetry of every one of these trajectory sets.
  B axes from the vertical monodromy (heretic_T016_census.tensor formula, eigenvectors kept).
"""
import csv, sys, os, numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial import cKDTree
from scipy.optimize import minimize_scalar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import craftsman_T013_lib as cl
m = np.ones(3)
def rhs(t, x):
    q = x[:6].reshape(3, 2); a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j]-q[i]; a[i] += d/np.dot(d, d)**1.5
    return np.concatenate([x[6:], a.ravel()])
def cloud(a, b, T, n=6000):
    x = np.array([-1, 0, 1, 0, 0, 0, a, b, a, b, -2*a, -2*b], float)
    s = solve_ivp(rhs, (0, T), x, method='DOP853', rtol=1e-10, atol=1e-11, t_eval=np.linspace(0, T, n+1))
    return s.y[:6, :-1].T.reshape(-1, 2), np.linalg.norm(s.y[:, -1]-x)
def Baxes(a, b, T, frac=0.0137):
    x = np.array([-1, 0, 1, 0, 0, 0, a, b, a, b, -2*a, -2*b], float)
    x0 = cl.flowvar(x, m, frac*T)[0]
    xe, M, V, quad, info = cl.flowvar(x0, m, T)
    q = x0[:6].reshape(3, 2); G0 = q.T @ q; Gi = np.linalg.inv(G0); B = Gi @ q.T @ (V[:3, 3:] @ q) @ Gi
    w, U = np.linalg.eigh(0.5*(B+B.T)); E = cl.energy(x0, m)
    return w*abs(E)**-0.5, np.arctan2(U[1, 0], U[0, 0]) % (np.pi/2)       # axes as a pair of lines: angle mod 90 deg
def asym(P, tree, phi, rms):
    c, s = np.cos(2*phi), np.sin(2*phi); R = np.array([[c, s], [s, -c]])
    return tree.query(P @ R.T)[0].mean()/rms
if __name__ == '__main__':
    rows = list(csv.DictReader(open('council/sessions/20261210-three-body/work/data/liao2017_equal_mass.csv')))
    per = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    Tmax = float(sys.argv[2]) if len(sys.argv) > 2 else 45.0
    print("orbit T | closure | floor (point reflection) | min mirror asym at phi (deg) | B axes (deg mod 90) | b1* b2* | verdict")
    tally = {}
    for cls in ('I.A', 'I.B', 'II.A', 'II.B', 'II.C'):
        rs = sorted([r for r in rows if r['cls'] == cls and float(r['T']) <= Tmax], key=lambda r: float(r['T']))[:per]
        for r in rs:
            a, b, T = float(r['v1']), float(r['v2']), float(r['T'])
            try:
                P, clo = cloud(a, b, T)
                if clo > 1e-5: print("%s_%s %.2f | closure %.1e SKIPPED" % (cls, r['n'], T, clo)); continue
                tree = cKDTree(P); rms = np.sqrt((P**2).sum(1).mean())
                floor = tree.query(-P)[0].mean()/rms
                grid = np.linspace(0, np.pi, 361)[:-1]; vals = np.array([asym(P, tree, g, rms) for g in grid]); k = vals.argmin()
                o = minimize_scalar(lambda g: asym(P, tree, g, rms), bounds=(grid[k]-0.01, grid[k]+0.01), method='bounded', options=dict(xatol=1e-7))
                bs, ang = Baxes(a, b, T)
                sym = o.fun < 20*max(floor, 1e-5)
                d = abs(((np.degrees(o.x) - np.degrees(ang)) + 45) % 90 - 45)
                v = ('MIRROR, axis of B off mirror by %.3f deg' % d) if sym else 'NO MIRROR'
                tally.setdefault(cls, [0, 0]); tally[cls][0 if sym else 1] += 1
                print("%s_%s %.2f | %.0e | %.1e | %.2e at %.2f | %.2f | %.3f %.3f | %s" % (cls, r['n'], T, clo, floor, o.fun, np.degrees(o.x) % 180, np.degrees(ang), bs[0], bs[1], v), flush=True)
            except Exception as ex:
                print(cls, r['n'], 'FAILED', ex)
    print("\nclass: mirror / no mirror")
    for k, v in tally.items(): print(k, v[0], '/', v[1])
