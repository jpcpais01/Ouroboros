"""INTUITIONIST T015 (run: about three minutes).  Calibration of the sign in Law K on an exactly reducible case.

One particle in the plane, potential V = -r^(-alpha)/alpha (homogeneous of degree -alpha).
A rosette is a relative periodic orbit: q(t+tau) = R_theta q(t)  (tau = radial period, theta = apsidal angle).
The reduced Poincare map is trivial (the reduced space at fixed E, L is a point), so Law K predicts
        (-1)^ind = - sign(dL*/dtheta),
where ind = Morse index of the action on loops with q(t+tau) = R_theta q(t)   (fixed tau and theta),
L* = L |E|^(p-1),  p = (2+alpha)/(2 alpha).
We compute ind by diagonalising the discretised second variation, and dL*/dtheta by finite differences.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def rhs(alpha):
    def f(t, y):
        x, yy, vx, vy = y
        r = np.hypot(x, yy)
        return [vx, vy, -x * r ** (-alpha - 2), -yy * r ** (-alpha - 2)]
    return f

def rosette(alpha, v0, dense=False):
    """start at pericentre (1,0) with velocity (0,v0), v0 > 1 (circular speed is 1); return tau, theta, E, L, sol"""
    f = rhs(alpha)
    def rdot(t, y):
        return y[0] * y[2] + y[1] * y[3]
    rdot.direction = 1.0   # r r' from negative to positive: pericentre
    rdot.terminal = False
    sol = solve_ivp(f, [0, 200], [1.0, 0.0, 0.0, v0], events=rdot, rtol=1e-12, atol=1e-13,
                    dense_output=True, first_step=1e-3, max_step=0.05, method='DOP853')
    # the event at t=0 is skipped by starting slightly later
    te = [t for t in sol.t_events[0] if t > 1e-6][0]
    ye = sol.sol(te)
    theta = np.unwrap(np.arctan2(sol.y[1], sol.y[0]))
    # angle at te
    ts = np.linspace(0, te, 20001)
    ys = sol.sol(ts)
    ang = np.unwrap(np.arctan2(ys[1], ys[0]))
    th = ang[-1]
    E = 0.5 * v0 ** 2 - 1.0 / alpha
    L = v0
    return te, th, E, L, sol

def morse_index(alpha, v0, N=1200):
    tau, th, E, L, sol = rosette(alpha, v0)
    h = tau / N
    ts = (np.arange(N)) * h
    qs = sol.sol(ts)[:2].T
    c, s = np.cos(th), np.sin(th)
    R = np.array([[c, -s], [s, c]])
    H = np.zeros((2 * N, 2 * N))
    for i in range(N):
        x = qs[i]; r = np.hypot(*x)
        # V = -r^-a / a ; Hess V = r^(-a-2) I - (a+2) r^(-a-4) x x^T
        V2 = r ** (-alpha - 2) * np.eye(2) - (alpha + 2) * r ** (-alpha - 4) * np.outer(x, x)
        H[2*i:2*i+2, 2*i:2*i+2] += -h * V2
        # kinetic term |xi_{i+1} - xi_i|^2 / h, with xi_N = R xi_0
        j = (i + 1) % N
        A = np.eye(2); B = np.eye(2) if j != 0 else R   # xi_{i+1} = B xi_j
        H[2*i:2*i+2, 2*i:2*i+2] += np.eye(2) / h
        H[2*j:2*j+2, 2*j:2*j+2] += (B.T @ B) / h
        H[2*i:2*i+2, 2*j:2*j+2] += -B / h
        H[2*j:2*j+2, 2*i:2*i+2] += -B.T / h
    w = np.linalg.eigvalsh(H)
    return tau, th, w[:6]

def Lstar_theta(alpha, v0):
    tau, th, E, L, _ = rosette(alpha, v0)
    p = (2 + alpha) / (2 * alpha)
    return L * abs(E) ** (p - 1), th, tau * abs(E) ** p

if __name__ == "__main__":
    for alpha in (0.5, 0.8, 1.2, 1.5):
        for v0 in ((1.05, 1.10) if alpha > 1.4 else (1.05, 1.15)):
            if 0.5 * v0 ** 2 - 1 / alpha >= 0:
                continue
            d = 1e-4
            l1, t1, T1 = Lstar_theta(alpha, v0 - d)
            l2, t2, T2 = Lstar_theta(alpha, v0 + d)
            l0, t0, T0 = Lstar_theta(alpha, v0)
            kappa = (l2 - l1) / (t2 - t1)
            fl = (T2 - T1) / (t2 - t1) / ((2 - alpha) / (2 * alpha) * l0)   # first law ratio, should be 1
            res = {}
            for N in (400, 800):
                tau, th, w = morse_index(alpha, v0, N)
                res[N] = w / (tau / N)          # eigenvalues of the continuous operator: w / h
            # symmetry zero modes (time shift, rotation) converge to 0 like h^2; genuine eigenvalues converge
            genuine = [(a, b) for a, b in zip(res[400], res[800]) if abs(b) > 0.5 * abs(a)]
            nneg = sum(1 for a, b in genuine if b < 0)
            print(f"alpha={alpha} v0={v0}: tau={tau:.6f} theta={th:.6f} (circular limit {2*np.pi/np.sqrt(2-alpha):.6f})")
            print(f"    first-law ratio {fl:.8f}   dL*/dtheta = {kappa:+.5f}")
            print(f"    lowest Hessian eigenvalues (w/h) N=400: {np.array2string(res[400][:4], precision=3)}")
            print(f"    lowest Hessian eigenvalues (w/h) N=800: {np.array2string(res[800][:4], precision=3)}")
            print(f"    smallest genuine eigenvalue = {genuine[0][1]:+.4e};  Morse index = {nneg};"
                  f"  (-1)^ind = {(-1)**nneg:+d};  Law K predicts -sign(kappa) = {int(-np.sign(kappa)):+d}")
