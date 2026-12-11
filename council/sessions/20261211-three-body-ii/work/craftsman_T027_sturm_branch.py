"""CRAFTSMAN T027: monodromy-free twisted Morse index on the planar rotating family of I.B_1 on both sides of the BRANCH POINT at
theta ~ 0.774 (a = 2 with no fold): eigenvalues of the discretised Jacobi operator in the window (-0.03, 0.03) by bisection on the
inertia count, grids refined by sub = 1, 2, 4; plus the count below the window.  Zero modes are those that shrink under refinement."""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_sturm as ST
m = np.ones(3); R = json.load(open(os.path.join(here, 'craftsman_T027_thetafold_I.B_1.json')))
for k in [int(u) for u in sys.argv[1].split(',')]:
    r = R[k]; x = np.array(r['x'])
    print(f"I.B_1 idx {k:3d} theta={r['theta']:+.6f} L*={r['Ls']:.6f} a={r['a'][0]:+.5f} b={r['b'][0]:+.5f} Delta={(2-r['a'][0])*(2-r['b'][0]):+.4f} rmin={r['rmin']:.4f}", flush=True)
    for sub in (1, 2, 4):
        N, below, ev = ST.eigs_near_zero(x, r['T'], r['theta'], m, 0.005, lo=-0.03, hi=0.03, sub=sub, tol=2e-6)
        print(f"      N={N:6d}: {below} eigenvalues below -0.03; in the window: {np.array2string(np.array(ev), precision=5, max_line_width=200)}", flush=True)
