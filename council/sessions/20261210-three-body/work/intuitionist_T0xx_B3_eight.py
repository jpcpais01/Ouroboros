# D = hemisphere distance between two Euler points; the strong-force figure-eight has length 6D (all six syzygies
# at Euler points, by Sym = Stab).  Also: crossing angle of [E_A,E_B] at E_B (to see that turns cannot be smooth).
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from intuitionist_T0xx_B3_pants import rhs, start, sph
EA = sph(np.pi/2, np.radians(60)); EB_lon = 180.0   # E_2 (lon 60) -> E_0 (lon 180), around C_1 (lon 120)
def land(a):
    # direction: angle a from the equator direction pointing toward C_1 (east, +lon), into the upper hemisphere
    e_east = np.array([-np.sin(np.radians(60)), np.cos(np.radians(60)), 0]); e_up = np.array([0, 0, 1.0])
    d = np.cos(a)*e_east + np.sin(a)*e_up
    ev = lambda s, y: y[2]; ev.terminal = True; ev.direction = -1
    sol = solve_ivp(rhs, (0, 400), start(EA, d), method='DOP853', rtol=1e-13, atol=1e-14, events=ev)
    y = sol.y_events[0][0]
    return sol.t_events[0][0], np.degrees(np.arctan2(y[1], y[0])) % 360, y
for a in np.radians([10, 30, 50, 60, 70, 80, 90]):
    L, lon, _ = land(a); print(f"a={np.degrees(a):5.1f}: length {L:.6f} lands lon {lon:.4f}")
a8 = brentq(lambda a: land(a)[1] - EB_lon, np.radians(30), np.radians(89), xtol=1e-14)
D, lon, y = land(a8)
v = y[3:]; v = v/np.linalg.norm(v)
# angle at arrival between -v (back along segment) and the arc direction toward C_1 (lon 120 is west of 180)
x = y[:3]; e_west = -np.array([-np.sin(np.pi), np.cos(np.pi), 0])
ang_in = np.degrees(np.arccos(np.clip(-v @ e_west, -1, 1)))
print(f"\nD = {D:.10f}  (start angle {np.degrees(a8):.6f} deg from the arc toward C_1)")
print(f"arrival at E_0: angle between segment and arc toward C_1 = {ang_in:.6f} deg  (90 would allow a smooth turn)")
print(f"figure-eight length 6D = {6*D:.10f};  per syzygy D/pi = {D/np.pi:.6f}")
# Gauss-Bonnet on the triangle cut off by [E_2,E_0] at C_1: A = pi - alpha - beta
alpha = np.degrees(a8); beta = ang_in
print(f"cut-off curvature A = pi - alpha - beta = {np.pi - np.radians(alpha) - np.radians(beta):.8f}")
