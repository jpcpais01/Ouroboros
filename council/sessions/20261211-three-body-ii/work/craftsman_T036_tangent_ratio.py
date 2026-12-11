"""CRAFTSMAN T036 (stand-behind round): the full distribution of the central-difference ratio  Delta dtheta / (-H* dL*)  along the two
planar rotating families of T031 (craftsman_T027_thetafold_<key>.json), which craftsman_T027_thetafold_analysis.out prints only at the
rows next to the folds.  Purpose: to state exactly what "ratio between 0.989 and 1.012 away from the folds" (T031 par. 5) covers."""
import numpy as np, sys, os, json, io, contextlib
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3
sys.argv = [sys.argv[0], '']                       # the analysis module loops over argv[1]; give it nothing
import importlib.util
spec = importlib.util.spec_from_file_location('tf', os.path.join(here, 'craftsman_T027_thetafold_analysis.py')); TF = importlib.util.module_from_spec(spec)
try:
    with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(TF)
except FileNotFoundError: pass                     # its main loop looks for a file with an empty key; the functions are defined before that
m = np.ones(3)
for key in ('I.A_2', 'I.B_1'):
    R = json.load(open(os.path.join(here, f'craftsman_T027_thetafold_{key}.json'))); n = len(R)
    th = np.array([r['theta'] for r in R]); Ls = np.array([r['Ls'] for r in R]); D = np.array([(2-r['a'][0])*(2-r['b'][0]) for r in R])
    Hs = np.array([TF.hill(np.array(r['x']), r['T'], r['theta'], L3.flowvar(np.array(r['x']), m, r['T'], 0.005)[1])[0] for r in R])
    dth = np.diff(th); dL = np.diff(Ls)
    kf = [k for k in range(1, n-1) if dth[k]*dth[k-1] < 0]; kL = [k for k in range(1, n-1) if dL[k]*dL[k-1] < 0]
    kz = [k for k in range(1, n) if np.sign(Hs[k]) != np.sign(Hs[k-1]) and np.sign(D[k]) != np.sign(D[k-1])]      # branch points: both change sign
    ev = sorted(set(kf+kL+kz)); k = np.arange(1, n-1)
    rat = D[k]*(th[k+1]-th[k-1])/(-Hs[k]*(Ls[k+1]-Ls[k-1]))
    dist = np.array([min(abs(j-e) for e in ev) if ev else 99 for j in k])
    print(f"{key}: {n} orbits, theta from {th.min():.4f} to {th.max():.4f}; theta-folds at idx {kf}, L*-folds at idx {kL}, branch points (H* and Delta both change sign) at idx {kz}")
    for dmin in (0, 1, 2, 3, 5):
        s = rat[dist >= dmin] if dmin else rat
        if len(s) == 0: continue
        print(f"   interior points at index distance >= {dmin} from every event: n = {len(s):3d};  ratio in [{s.min():.4f}, {s.max():.4f}];  median |ratio-1| = {np.median(abs(s-1)):.1e};  within 1%: {(abs(s-1) < 0.01).sum()},  within 2%: {(abs(s-1) < 0.02).sum()}")
    bad = [(int(j), round(float(r), 4)) for j, r in zip(k, rat) if abs(r-1) > 0.02]; print('   points off by more than 2% (idx, ratio):', bad)
