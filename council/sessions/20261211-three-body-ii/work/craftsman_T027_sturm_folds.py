"""CRAFTSMAN T027: the twisted Morse index (inertia count, craftsman_T027_sturm.py; no monodromy) on both sides of the theta-folds,
L*-folds and of the branch point found on the planar rotating families of I.A_2 and I.B_1 (craftsman_T027_thetafold_<key>.json).
Staircase N(sigma) = #{eigenvalues < sigma} at sigma = -1e-2, -1e-3, -1e-4, +1e-4, +1e-3, +1e-2, on grids refined by sub = 2, 4, 8 (, 16).
The two symmetry zero modes lie in |sigma| < 1e-4 on fine grids, so INDEX = N(-1e-4) when the staircase has its only step of 2 between -1e-4 and +1e-4
and is stable under refinement."""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_sturm as ST
m = np.ones(3); SIG = (-1e-2, -1e-3, -1e-4, 1e-4, 1e-3, 1e-2)
jobs = {'I.A_2': (0, 2, 5, 6), 'I.B_1': (0, 20, 30, 47, 53, 70, 75, 79, 82)}
for key in sys.argv[1].split(','):
    R = json.load(open(os.path.join(here, f'craftsman_T027_thetafold_{key}.json')))
    for k in jobs[key]:
        r = R[k]; x = np.array(r['x'])
        print(f"{key} idx {k:3d} theta={r['theta']:+.6f} L*={r['Ls']:.6f} Delta={(2-r['a'][0])*(2-r['b'][0]):+.4f} rmin={r['rmin']:.4f}", flush=True)
        for sub in [int(u) for u in sys.argv[2].split(',')]:
            N, c = ST.counts(x, r['T'], r['theta'], m, 0.005, SIG, sub=sub)
            print(f"      N={N:6d}: N(sigma) = {c}", flush=True)
