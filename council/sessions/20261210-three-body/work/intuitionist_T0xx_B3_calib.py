# Calibration for the floor delta >= pi.  The upper hemisphere is conformal to the half-strip
#   S = {Re w > 0, 0 < Im w < pi}  via  zeta = cosh w  (UHP),  zeta_d = (zeta - i sqrt3)/(zeta + i sqrt3) (unit disk),
#   s = inverse stereographic(zeta_d)  (north = Lagrange point).
# Under this map: C_0 -> Re w = +infinity, the two collision points C_1, C_2 -> the corners 0 and i*pi,
# the two equator arcs adjacent to C_0 -> the rays Im w = 0 and Im w = pi, the third arc -> the segment Re w = 0.
# Write the strong-force metric as rho(w)^2 |dw|^2.  If rho >= 1 on S then F = Im w is 1-Lipschitz for g, so every
# path from one adjacent arc to the other has g-length >= pi.  We tabulate rho.
import numpy as np
N = np.array([[np.cos(a), np.sin(a), 0.0] for a in (0, 2*np.pi/3, 4*np.pi/3)])
def rho(w):
    z = np.cosh(w)
    zd = (z - 1j*np.sqrt(3))/(z + 1j*np.sqrt(3))
    r2 = abs(zd)**2
    s = np.array([2*zd.real, 2*zd.imag, 1 - r2])/(1 + r2)
    Ut = np.sum(1/(1 - N @ s))
    return np.sqrt(Ut/2) * 2/(1 + r2) * (2*np.sqrt(3)/abs(z + 1j*np.sqrt(3))**2) * abs(np.sinh(w))
# where do the special points go?
for name, w in [("w=0", 1e-9+0j), ("w=i pi", 1e-9+1j*np.pi*(1-1e-12)), ("w=i pi/2", 1e-12+1j*np.pi/2), ("w=10+i pi/2", 10+1j*np.pi/2)]:
    z = np.cosh(w); zd = (z - 1j*np.sqrt(3))/(z + 1j*np.sqrt(3)); r2 = abs(zd)**2
    s = np.array([2*zd.real, 2*zd.imag, 1 - r2])/(1 + r2)
    print(f"{name:12s} -> s = {np.round(s,6)}, lon = {np.degrees(np.arctan2(s[1], s[0]))%360:.3f}")
X = np.linspace(0, 12, 2401); Y = np.linspace(0, np.pi, 1201)[1:-1]
best = (9, None)
rows = []
for x in X:
    vals = [rho(x + 1j*y) for y in Y]
    m = min(vals); rows.append((x, m, vals[len(Y)//2]))
    if m < best[0]: best = (m, x)
print("min over grid of rho:", best)
for x, m, mid in rows[::100]:
    print(f"Re w = {x:6.2f}:  min_y rho = {m:.8f}   rho(mid) = {mid:.8f}   rho-1 = {m-1:.3e}")
# fine look near the Neumann edge Re w = 0
print("edge Re w=0+:", min(rho(1e-9 + 1j*y) for y in Y))
