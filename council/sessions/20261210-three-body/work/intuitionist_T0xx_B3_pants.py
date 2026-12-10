# INTUITIONIST, breakout B3: Montgomery's strong-force pants, numerical companion to the proofs.
# Metric (equal unit masses, U = sum 1/r_ij^2, E = 0, L = 0, I const), normalised so that length = action:
#   g = 2U * (sum m|dq|^2) reduced  =  (Ut/2) * g_round(S^2, radius 1),   Ut = I*U = sum_k 1/(1 - n_k . s)
# n_k = collision points C_k on the equator at longitudes 0, 120, 240 deg; Lagrange points = poles.
# Checks: (1) K <= 0, K = 0 only at poles; (2) total curvature of a hemisphere = -pi; (3) end circumference -> 2pi;
#         (4) delta = inf hemisphere distance between two equator arcs (perpendicular-foliation method).
import numpy as np
from scipy.integrate import solve_ivp
N = np.array([[np.cos(a), np.sin(a), 0.0] for a in (0, 2*np.pi/3, 4*np.pi/3)])

def Ut(x):
    c = N @ x
    return np.sum(1.0/(1.0 - c))

def grad_u(x):
    # tangential round-sphere gradient of u = 0.5*log(Ut/2)
    c = N @ x
    U = np.sum(1/(1-c))
    gU = np.sum(((N - np.outer(c, x)).T / (1-c)**2).T, axis=0)
    return gU/(2*U)

def Kdens(x):
    # K * e^{2u} = 1 - Lap0 u  (density of K dA w.r.t. round area)
    c = N @ x
    U = np.sum(1/(1-c)); LU = np.sum(2/(1-c)**2)
    G = (N - np.outer(c, x)).T / (1-c)**2      # columns: grad of 1/(1-c_k)
    gU = G.sum(axis=1)
    lapu = 0.5*(LU/U - gU @ gU / U**2)
    return 1 - lapu

def K(x):
    return Kdens(x) * 2 / Ut(x)

def sph(th, ps):   # th = colatitude from north (Lagrange) pole
    return np.array([np.sin(th)*np.cos(ps), np.sin(th)*np.sin(ps), np.cos(th)])

def rhs(s, y):
    x, v = y[:3], y[3:]
    gu = grad_u(x); vv = v @ v
    a = -vv*x - 2*(gu @ v)*v + vv*gu
    return np.concatenate([v, a])

def start(x, d):
    # unit g-speed initial velocity along tangent direction d at x
    d = d - (d @ x)*x; d /= np.linalg.norm(d)
    return np.concatenate([x, d*np.sqrt(2/Ut(x))])

def eq_event(s, y): return y[2]
eq_event.terminal = True

def shoot_to_equator(x0, d0, smax=200.0, sgn=None):
    ev = lambda s, y: y[2]
    ev.terminal = True
    ev.direction = 0 if sgn is None else sgn
    y0 = start(x0, d0)
    # step off the equator first if starting on it
    sol = solve_ivp(rhs, (0, smax), y0, method='DOP853', rtol=1e-11, atol=1e-12, events=ev,
                    first_step=1e-6, dense_output=False)
    if sol.t_events[0].size and sol.t_events[0][0] < 1e-8 and sol.t_events[0].size == 1:
        pass
    return sol

if __name__ == '__main__':
    print("== (1) curvature on a grid ==")
    ths = np.linspace(1e-3, np.pi-1e-3, 400); pss = np.linspace(0, 2*np.pi, 721)
    Kmax = -1e9; arg = None; Kmin = 1e9
    for th in ths:
        for ps in pss:
            x = sph(th, ps)
            if np.min(1 - N @ x) < 1e-6: continue
            k = K(x)
            if k > Kmax: Kmax, arg = k, (th, ps)
            Kmin = min(Kmin, k)
    print(f"max K on grid = {Kmax:.3e} at colat {arg[0]:.4f}, lon {arg[1]:.4f};  min K = {Kmin:.4f}")
    print(f"K at north pole = {K(np.array([0,0,1.0])):.3e};  K at Euler point (lon 60) = {K(sph(np.pi/2, np.pi/3)):.5f}")
    # (2) total curvature of the upper hemisphere: integral of Kdens dA0 (bounded integrand)
    from scipy.integrate import dblquad
    # integrate in C_0-centred polar coords to handle the three ends: split by symmetry -> use plain grid with fine mesh
    nth, nps = 1500, 3000
    th = (np.arange(nth)+0.5)*(np.pi/2)/nth; ps = (np.arange(nps)+0.5)*2*np.pi/nps
    TH, PS = np.meshgrid(th, ps, indexing='ij')
    X = np.stack([np.sin(TH)*np.cos(PS), np.sin(TH)*np.sin(PS), np.cos(TH)], -1)
    C = X @ N.T
    U = np.sum(1/(1-C), -1); LU = np.sum(2/(1-C)**2, -1)
    G = (N[None, None, :, :] - C[..., None]*X[..., None, :]) / ((1-C)**2)[..., None]
    gU = G.sum(-2)
    lapu = 0.5*(LU/U - np.sum(gU*gU, -1)/U**2)
    tot = np.sum((1 - lapu)*np.sin(TH))*(np.pi/2/nth)*(2*np.pi/nps)
    print(f"== (2) total curvature of upper hemisphere = {tot:.6f}   (-pi = {-np.pi:.6f})")
    # (3) circumference of small circles about C_0 (radius r on the sphere)
    print("== (3) g-length of circle of round radius r about C_0 ==")
    for r in (0.3, 0.1, 0.03, 0.01, 0.001):
        phis = np.linspace(0, 2*np.pi, 4001)[:-1]
        e1 = np.array([0, 1.0, 0]); e2 = np.array([0, 0, 1.0])
        L = 0
        for ph in phis:
            x = np.cos(r)*N[0] + np.sin(r)*(np.cos(ph)*e1 + np.sin(ph)*e2)
            L += np.sqrt(Ut(x)/2)*np.sin(r)*(2*np.pi/len(phis))
        print(f"  r={r:7.3f}: length = {L:.6f}   (2pi = {2*np.pi:.6f})")
