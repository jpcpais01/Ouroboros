"""CRAFTSMAN T027: search for a theta-FOLD (extremum of the rotation angle along a planar rotating family at fixed masses), to test
INTUITIONIST K1 (T024): at a simple extremum of theta the Hill determinant vanishes, the index changes parity, and Delta=(2-a)(2-b)
does NOT vanish (no stability change).  Pseudo-arclength continuation (craftsman_T013_cont.run) from Li-Liao L=0 orbits.
usage: python3 craftsman_T027_thetafold.py <key> [nsteps] [ds]"""
import numpy as np, sys, os, csv, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_cont as C, craftsman_T013_lib as L3
key = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 400; ds = float(sys.argv[3]) if len(sys.argv) > 3 else 0.01
row = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2017_equal_mass.csv')))}[key]
vx, vy, T = float(row['v1']), float(row['v2']), float(row['T'])
x0 = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float)
state = dict(prev=None, dth=None, folds=0)
def stop(r):
    if state['prev'] is not None:
        d = r['theta']-state['prev']
        if state['dth'] is not None and d*state['dth'] < 0:
            state['folds'] += 1; print('  *** theta-fold near theta=%.6f  L*=%.6f T*=%.6f a=%.6f b=%.6f c=%.6f' % (r['theta'], r['Ls'], r['Ts'], r['a'][0], r['b'][0], r['c']), flush=True)
        state['dth'] = d
    state['prev'] = r['theta']
    return r['rmin'] < 4e-3 or abs(r['theta']) > 6.5 or state['folds'] >= 2
recs = C.run(x0, T, 'theta', 0.0, dict(m=np.ones(3)), ds, n, h=0.005, direction=+1, out=os.path.join(here, f'craftsman_T027_thetafold_{key}.json'), dsmax=0.04, stop=stop)
th = np.array([r['theta'] for r in recs]); Ls = np.array([r['Ls'] for r in recs])
print(key, 'points', len(recs), 'theta range [%.4f, %.4f]' % (th.min(), th.max()), 'theta-folds', state['folds'],
      'L*-folds', int(np.sum(np.diff(np.sign(np.diff(Ls))) != 0)), 'end rmin %.4f' % recs[-1]['rmin'])
