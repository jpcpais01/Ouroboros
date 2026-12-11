"""CRAFTSMAN T018: HERETIC's prediction (b), T016: along the PLANAR rotating family through I.B_1 the free vertical index obeys
2 - c = (1 - b1/chi)(1 - b2/chi) theta^2 = 1.580 theta^2;  and (c): I.A_152, I.A_187, I.B_44 are born vertically unstable (2 - c < 0)."""
import numpy as np, sys, os, csv
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3
m = np.ones(3)
rows = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2017_equal_mass.csv')))}
pred = {'I.A_1': 0.799862, 'I.B_1': 1.580, 'I.A_152': -0.45, 'I.A_187': -0.63, 'I.B_44': -0.018}
for key in sys.argv[1:]:
    r = rows[key]; vx, vy, T = float(r['v1']), float(r['v2']), float(r['T'])
    x = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy]); E0 = L3.energy(x, m); h = float(os.environ.get('H0', '0.005'))
    try:
        x, T, res, aux = L3.newton(x, T, 0.0, m, h=h, E0=E0)
        M = aux[1]; Y = np.linalg.lstsq(M-np.eye(12), L3.JB@x, rcond=1e-9)[0]
        print(f"{key}: closure {res:.1e}; prediction 2-c = {pred.get(key)} theta^2")
        for th in (0.005, 0.01, 0.02, 0.04):
            x2, T2, res2, aux2 = L3.newton(x+th*Y, T, th, m, h=h, E0=E0)
            s = L3.summary(x2, T2, th, m, aux2)
            print(f"   theta={th:.3f} res={res2:.0e}  (2-c)/theta^2 = {(2-s['c'].real)/th**2:+.5f}   L*/theta = {s['Ls']/th:+.6f}  a={s['a'].real:+.6f} b={s['b'].real:+.6f}", flush=True)
    except Exception as e: print(key, 'failed:', e)
