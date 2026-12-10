# CRAFTSMAN T018: the Suvakov-Shibayama (CMDA 124, 2016) choreographies, initial data as transcribed on
# https://www.clas.kitasato-u.ac.jp/~fujiwara/nBody/SuvakovShibayama/SuvakovShibayamaChoreography.html
# (15 digits for v1, period to ~6 digits). Refine T by the reversor: T = 2 t*, t* = the syzygy time near T/2 at
# which body 3 is in the middle and q1+q2 ~ 0. Then test choreography at T/3 and Theorem C quantities.
import sys, numpy as np
from scipy.integrate import solve_ivp
W = __file__.rsplit('/', 1)[0]; sys.path.insert(0, W)
from craftsman_T018_syzygy_times import make_rhs, area, middle
import craftsman_T018_choreo as C
ICS = {2: (0.322184765624991, 0.647989160156249, 51.3958), 3: (0.257841699218752, 0.687880761718747, 55.6431),
       4: (0.568991007042164, 0.449428951346711, 51.9645), 22: (0.698073236083981, 0.328500769042967, 100.846)}
for k, (vx, vy, T0) in ICS.items():
    y0 = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float)
    sol = solve_ivp(make_rhs((1, 1, 1)), (0, 0.6*T0), y0, method='DOP853', rtol=1e-13, atol=1e-13, events=area, dense_output=True)
    best = None
    for t, y in zip(sol.t_events[0], sol.y_events[0]):
        q = y[:6].reshape(3, 2); v = y[6:].reshape(3, 2)
        d = np.linalg.norm(q[2]) + np.linalg.norm(q[0]+q[1]) + np.linalg.norm(v[0]-v[1])
        if abs(t - T0/2) < 0.05*T0 and (best is None or d < best[1]): best = (t, d)
    T = 2*best[0]
    o = C.run((f'SS#{k}', vx, vy, T))
    print(f'SS#{k}: T_table={T0} T_refined={T:.6f} Fix(R) err at T/2={best[1]:.1e} | ' + ', '.join(f'{a}={b}' for a, b in o.items() if a not in ('key', 'T')))
# --- necklace comparison with the figure-eight satellite of the same n_s -------------------------------------
from craftsman_T018_analyze_times import canon
def syzseq(vx, vy, T):
    y0 = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float)
    sol = solve_ivp(make_rhs((1, 1, 1)), (0, T/2), y0, method='DOP853', rtol=1e-13, atol=1e-13, events=area)
    ev = [middle(y) for t, y in zip(sol.t_events[0], sol.y_events[0]) if 1e-8*T < t < T/2-1e-8*T]
    sw = {1: 2, 2: 1, 3: 3}
    return C.reduce_cyclic([3] + ev + [3] + [sw[s] for s in ev[::-1]])
for k, (vx, vy, T0) in ICS.items():
    y0 = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float)
    sol = solve_ivp(make_rhs((1, 1, 1)), (0, 0.6*T0), y0, method='DOP853', rtol=1e-13, atol=1e-13, events=area)
    t = min(sol.t_events[0], key=lambda t: abs(t-T0/2) if True else 0)
    s = syzseq(vx, vy, 2*t if abs(2*t-T0) < 0.01*T0 else T0)
    sat = [1, 2, 3]*(len(s)//3)
    e = C.eps_word(s)
    print(f'SS#{k}: n_s={len(s)} syzygy seq {"".join(map(str,s))}  equals eight-satellite necklace: {canon(s)==canon(sat)}  LR word {"".join("L" if x>0 else "R" for x in e)}')
