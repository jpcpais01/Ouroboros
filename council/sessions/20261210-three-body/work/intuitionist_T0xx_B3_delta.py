# delta = inf of hemisphere distance between two equator arcs (arc lon(0,120) and arc lon(240,360), sharing C_0 at lon 0).
# Perpendiculars from a geodesic line foliate the (CAT(0)) hemisphere side and realise the distance to it,
# so d(p', arc) is the length along the perpendicular through p'.  For each start point on arc (0,120) we shoot
# perpendicularly into the upper hemisphere and record where/when it returns to the equator.
import numpy as np
from scipy.integrate import solve_ivp
from intuitionist_T0xx_B3_pants import rhs, start, sph
def run(psi):
    x0 = sph(np.pi/2, psi)
    y0 = start(x0, np.array([0, 0, 1.0]))
    ev = lambda s, y: y[2]
    ev.terminal = True; ev.direction = -1
    sol = solve_ivp(rhs, (0, 400), y0, method='DOP853', rtol=1e-12, atol=1e-13, events=ev)
    if not sol.t_events[0].size: return None
    y = sol.y_events[0][0]; lon = np.degrees(np.arctan2(y[1], y[0])) % 360
    # crossing angle with the equator (round angle = g angle, conformal)
    v = y[3:]; ang = np.degrees(np.arcsin(abs(v[2])/np.linalg.norm(v)))
    return sol.t_events[0][0], lon, ang
print(" start lon |  length   hit lon   hit angle(deg)  arc")
best = 1e9
for psi_deg in [60, 50, 40, 30, 25, 20, 15, 10, 7, 5, 3, 2, 1, 0.5, 0.2, 0.1, 0.03, 0.01, 0.003, 0.001]:
    r = run(np.radians(psi_deg))
    if r is None: print(psi_deg, "no return"); continue
    L, lon, ang = r
    arc = 'arc1 (240-360)' if lon > 240 else ('arc0 (120-240)' if lon > 120 else 'same arc!?')
    print(f" {psi_deg:8.3f}  | {L:9.5f} {lon:9.3f}   {ang:8.3f}      {arc}   L-pi = {L-np.pi:+.3e}")
    if lon > 240: best = min(best, L)
print("min length over hits on the adjacent arc:", best, " pi =", np.pi)
