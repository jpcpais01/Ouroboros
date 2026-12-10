# INTUITIONIST T033: Floquet multiplier of the strong-force (model) figure-eight, from the Jacobi equation
# j'' + K j = 0 along the unit-speed closed geodesic of g = lam |dzeta|^2 (T021 closed forms).  Compare with the
# Newton-family eight continued to alpha -> 2 (intuitionist_T033_moore_alpha.out).
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
a, b = sp.symbols('a b', real=True)
lam = (1 + 4/((a-1)**2 + b**2) + 4/((a+1)**2 + b**2))/(a**2 + b**2 + 3)
phi = sp.log(lam)/2
r2 = a**2 + b**2; P = (r2 + 3)**2 + 4*b**2
K = -2*((r2 + 3)**2 - 12*b**2 + 0*a)*0  # placeholder, use Laplacian form below for safety
K = -(sp.diff(phi, a, 2) + sp.diff(phi, b, 2))/lam
fphi = sp.lambdify((a, b), [sp.diff(phi, a), sp.diff(phi, b)], 'numpy')
fK = sp.lambdify((a, b), K, 'numpy'); flam = sp.lambdify((a, b), lam, 'numpy')
def rhs(s, Y):
    x, y, u, v, j, jp = Y
    px, py = fphi(x, y); sp2 = u*u + v*v
    return [u, v, -2*(px*u + py*v)*u + sp2*px, -2*(px*u + py*v)*v + sp2*py, jp, -fK(x, y)*j]
def shoot(theta, L, j0=(1, 0), dense=False):
    sp0 = 1/np.sqrt(flam(0.0, 0.0))
    Y0 = [0.0, 0.0, sp0*np.cos(theta), sp0*np.sin(theta), *j0]
    return solve_ivp(rhs, (0, L), Y0, method='DOP853', rtol=1e-12, atol=1e-13, dense_output=dense)
D = 3.7607462604; th = np.deg2rad(67.064501)
# refine: after length D the geodesic must hit the real axis at zeta = 3 (Euler point E_1)
def miss(t):
    Y = shoot(t, D).y[:, -1]; return Y[1]
s = shoot(th, D).y[:, -1]
print("after length D: zeta = %.10f %+.3e i" % (s[0], s[1]))
c1 = shoot(th, 6*D, (1, 0)).y[:, -1]; c2 = shoot(th, 6*D, (0, 1)).y[:, -1]
print("after 6D: zeta = %.3e %+.3e i (closure), velocity %.6f %+.6f" % (c1[0], c1[1], c1[2], c1[3]))
M = np.array([[c1[4], c2[4]], [c1[5], c2[5]]])
ev = np.linalg.eigvals(M)
print("Jacobi monodromy over one period (length 6D):", M.ravel(), " det", np.linalg.det(M))
print("model eight Floquet multipliers:", ev, "  log Lambda / ell_8 =", np.log(max(abs(ev)))/(6*D))
