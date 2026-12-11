"""CRAFTSMAN T002: inertial-frame direction of each pair vector r_ij along Moore's eight:
winding number and total oscillation of the continuous angle theta_ij(t). (Hypothesis of the floor theorem:
some pair takes two antiparallel directions, i.e. osc(theta_ij) >= pi.)"""
import numpy as np
from scipy.integrate import solve_ivp
import importlib.util
spec = importlib.util.spec_from_file_location('fl', 'council/sessions/20261211-three-body-ii/work/craftsman_T002_firstlaw_lib.py')
fl = importlib.util.module_from_spec(spec); spec.loader.exec_module(fl)
m = np.ones(3)
y0 = fl.y0_mass(-0.69423378, -1.06544989, 1.0)
from scipy.optimize import least_squares
def res(u):
    y = fl.y0_mass(u[0], u[1], 1.0); return fl.flow(y, u[2], m)[:12] - y
u = least_squares(res, [-0.69423378, -1.06544989, 6.32591398], xtol=1e-15, ftol=1e-15, gtol=1e-15, method='lm').x
y0 = fl.y0_mass(u[0], u[1], 1.0); T = u[2]
s = solve_ivp(fl.rhs, (0, T), np.concatenate([y0, np.zeros(6)]), args=(m,), method='DOP853', rtol=1e-12, atol=1e-12, t_eval=np.linspace(0, T, 20001))
x = s.y[:6].T.reshape(-1, 3, 2)
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    d = x[:, j] - x[:, i]
    th = np.unwrap(np.arctan2(d[:, 1], d[:, 0]))
    print(f"pair ({i+1},{j+1}): winding = {(th[-1]-th[0])/(2*np.pi):+.6f}, oscillation of theta = {(th.max()-th.min())/np.pi:.6f} pi")
E, L = fl.energy_L(y0, m)
print("T* =", T*abs(E)**1.5, "  floor 3*pi/sqrt2 =", 3*np.pi/np.sqrt(2), "  pi/2 =", np.pi/2)
