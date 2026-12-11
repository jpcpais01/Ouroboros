"""refine the multipliers of a spatial family on a list of theta values, starting from the stored continuation.
usage: python3 craftsman_T018_spatial_refine.py <long|short> th_lo th_hi n"""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T018_spatial as S
m = np.ones(3); ax = sys.argv[1]; lo, hi, npt = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
R = [json.loads(l) for l in open(os.path.join(here, f'craftsman_T018_spatial_{ax}.jsonl'))]
z8, T8 = S.eight(); E0 = S.energy(z8, m)
J = S.angmom(np.array(R[3]['z']), m); n = J/np.linalg.norm(J)*np.sign(R[3]['Ls'])     # rotation axis of the stored family
th_s = np.array([r['theta'] for r in R])
for th in np.linspace(lo, hi, npt):
    k = int(np.argmin(abs(th_s-th))); k2 = k+1 if k+1 < len(R) else k-1
    za, zb = np.array(R[k]['z']), np.array(R[k2]['z']); w = (th-th_s[k])/(th_s[k2]-th_s[k])
    zp = za+w*(zb-za); Tp = R[k]['tau']+w*(R[k2]['tau']-R[k]['tau'])
    z, tau, res, M = S.newton(zp, Tp, n, th, m, E0)
    ev, rem = S.multipliers(M, n, th, m)
    onc = np.abs(np.abs(ev)-1) < 3e-6
    ang = np.sort(np.abs(np.angle(ev[onc])))[::2]
    off = ev[~onc]
    print('theta=%.5f res=%.0e  max|ev|=%.7f  angles on circle: %s   off circle: %s' % (th, res, np.abs(ev).max(), np.round(ang, 5), np.round(off[np.abs(off) > 1], 5)), flush=True)
