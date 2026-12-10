# SKEPTIC T028: independent audit of the Intuitionist's T021 strong-force pants formulas.
# (1) lambda(zeta) re-derived from physical triangles (Jacobi coordinates, Hopf ratio), NOT from the T021 formula.
# (2) curvature K = -Lap log lambda / (2 lambda) symbolically vs the T021 closed form.
# (3) half-strip density rho^2 = lambda(cosh w) |sinh w|^2 vs the T021 formula; the floor rho^2 >= 1 + 2/(S+t).
# (4) D = hemisphere distance between Euler points (0 and 3 in zeta), by direct discrete path minimisation.
import numpy as np, sympy as sp
from scipy.optimize import minimize

rng = np.random.default_rng(1)
lam = lambda z: (1/(abs(z)**2+3))*(1+4/abs(z-1)**2+4/abs(z+1)**2)

# ---------- (1) metric from first principles ----------
# unit masses; JM metric (length = action) = 2U * mass metric; horizontal metric on {I = const}/S^1 in the Hopf
# ratio w = xi2/xi1 is I |dw|^2/(1+|w|^2)^2  (S^3 of radius sqrt(I) -> S^2 of radius sqrt(I)/2).
# So g = 2 (I U) |dw|^2/(1+|w|^2)^2 = 2 Utilde |dw|^2/(1+|w|^2)^2, scale invariant.  zeta = sqrt(3) w.
def Ut_from_w(w):
    xi1, xi2 = 1.0+0j, w            # Jacobi vectors (any scale)
    # invert: xi1 = (q2-q1)/sqrt2, xi2 = (2q3-q1-q2)/sqrt6, centre of mass 0
    q1 = -xi1/np.sqrt(2) - xi2/np.sqrt(6); q2 = xi1/np.sqrt(2) - xi2/np.sqrt(6); q3 = 2*xi2/np.sqrt(6)
    I = abs(q1)**2+abs(q2)**2+abs(q3)**2
    U = 1/abs(q1-q2)**2+1/abs(q1-q3)**2+1/abs(q2-q3)**2
    return I*U
err = 0
for _ in range(2000):
    w = complex(*rng.normal(size=2))*rng.choice([0.2, 1, 5])
    g_w = 2*Ut_from_w(w)/(1+abs(w)**2)**2            # coefficient of |dw|^2
    z = np.sqrt(3)*w
    g_z = lam(z)*3                                    # lambda |dzeta|^2 = 3 lambda |dw|^2
    err = max(err, abs(g_w/g_z-1))
print(f"(1) lambda vs first-principles JM metric, 2000 random shapes: max rel err {err:.2e}")
# landmarks in w: collisions w=inf, -+1/sqrt3 ; Lagrange +-i ; Euler (q3 midpoint) w=0
print("    collisions zeta = inf, -1, +1; Lagrange zeta =", np.sqrt(3)*1j, "; Euler E0 zeta = 0")

# ---------- (2) curvature ----------
a, b = sp.symbols('a b', real=True)
r2 = a**2+b**2
L = ((r2+3)**2+4*b**2)/((r2+3)*((a-1)**2+b**2)*((a+1)**2+b**2))
K = -(sp.diff(sp.log(L), a, 2)+sp.diff(sp.log(L), b, 2))/(2*L)
P = (r2+3)**2+4*b**2
z2p3 = (a**2-b**2+3)**2+(2*a*b)**2       # |zeta^2+3|^2
z2m1 = (a**2-b**2-1)**2+(2*a*b)**2       # |zeta^2-1|^2
Kclaim = -2*z2p3*z2m1*(5*(r2+3)**2+4*b**2)/((r2+3)*P**3)
res = sp.simplify(sp.together(K-Kclaim))
print("(2) K - K_claim simplifies to:", res)
Kn = sp.lambdify((a, b), K)
print(f"    K at Euler 0: {Kn(0.0,0.0):.12f} (claim -10/27 = {-10/27:.12f}); at Lagrange: {Kn(0.0,np.sqrt(3)):.3e}")
print(f"    K at Euler 3: {Kn(3.0,0.0):.12f}")

# ---------- (3) half-strip ----------
x, y = sp.symbols('x y', real=True)
S, t = sp.sinh(x)**2, sp.sin(y)**2
zc = sp.cosh(x+sp.I*y)
are, aim = sp.re(sp.expand_complex(zc)), sp.im(sp.expand_complex(zc))
rho2 = L.subs({a: are, b: aim}, simultaneous=True)*(sp.sinh(x)**2+sp.sin(y)**2)   # |sinh w|^2 = sinh^2x + sin^2y
rho2c = (S+4-t+4*S*t/(S+4-t))/(S+t)
f1 = sp.lambdify((x, y), rho2); f2 = sp.lambdify((x, y), rho2c)
mx = 0; mn = 1e9
for _ in range(5000):
    xx = rng.uniform(1e-3, 6); yy = rng.uniform(1e-3, np.pi-1e-3)
    mx = max(mx, abs(f1(xx, yy)/f2(xx, yy)-1))
    s_, t_ = np.sinh(xx)**2, np.sin(yy)**2
    mn = min(mn, f2(xx, yy)-(1+2/(s_+t_)))
print(f"(3) rho^2 vs claimed strip formula: max rel err {mx:.2e};  min of rho^2-(1+2/(S+t)) over samples {mn:.3e}")
# near the corners w=0 (zeta=1) the density is ~ 2/|w|: a quarter circle there has length ~ pi
for eps in [1e-2, 1e-3, 1e-4]:
    th = np.linspace(0, np.pi/2, 4001); ww = eps*np.exp(1j*th)
    dens = np.sqrt(f2(ww.real, ww.imag)); ln = np.trapezoid(dens*eps, th)
    lb = np.trapezoid(np.sqrt(1+2/(np.sinh(ww.real)**2+np.sin(ww.imag)**2))*eps, th)
    print(f"    quarter circle radius {eps:g} at corner C_1 (ray y=0 -> segment x=0): length {ln:.6f}; "
          f"lower bound from rho^2>=1+2/(S+t): {lb:.6f}")

# ---------- (4) D ----------
def length(pts):
    z = np.concatenate([[0j], pts[:len(pts)//2]+1j*pts[len(pts)//2:], [3+0j]])
    m = 0.5*(z[1:]+z[:-1]); return np.sum(np.sqrt(lam(m))*abs(np.diff(z)))
for N in [100, 200, 400]:
    s = np.linspace(0, 1, N+1)[1:-1]
    x0 = np.concatenate([3*s, 1.5*np.sin(np.pi*s)])
    r = minimize(length, x0, method='L-BFGS-B', bounds=[(None, None)]*(N-1)+[(1e-9, None)]*(N-1),
                 options=dict(maxiter=20000, maxfun=10**7, ftol=1e-15, gtol=1e-12))
    print(f"(4) N={N}: discrete D = {r.fun:.9f}")
print("    T021 claims D = 3.7607462604, 6D = 22.5644775624, D/pi = 1.1971")
