"""CRAFTSMAN T018: SPATIAL three-body problem, relative periodic orbits  Phi_tau(z) = R_n(theta) z  (rotation by theta about
a fixed axis n), with the 18x18 tangent map (DOP853 on the variational equations; the eight has no close approach).
State z = (q1,q2,q3, v1,v2,v3) in R^18.  Used to test HERETIC's tumbling law (T3), T016: the families born from the
figure-eight by rotation about its two in-plane axes.
Spectrum of A = R_n(-theta) M on the centre-of-mass-free 12-space: 1 four times (H, J_n and their conjugates),
e^{+-i theta} once (rotations about the two axes orthogonal to n), and three reciprocal pairs: the reduced multipliers."""
import numpy as np, sys, os, json
from scipy.integrate import solve_ivp
PAIRS = ((0, 1), (0, 2), (1, 2))
def acc_hess(q, m):
    a = np.zeros((3, 3)); H = np.zeros((9, 9))
    for i, j in PAIRS:
        d = q[j]-q[i]; r2 = d@d; r = np.sqrt(r2); r3 = r2*r
        a[i] += m[j]*d/r3; a[j] -= m[i]*d/r3
        G = np.eye(3)/r3 - 3*np.outer(d, d)/(r3*r2)          # d(d/r^3)/dd
        H[3*i:3*i+3, 3*j:3*j+3] += m[j]*G; H[3*i:3*i+3, 3*i:3*i+3] -= m[j]*G
        H[3*j:3*j+3, 3*i:3*i+3] += m[i]*G; H[3*j:3*j+3, 3*j:3*j+3] -= m[i]*G
    return a, H
def field(z, m):
    a, _ = acc_hess(z[:9].reshape(3, 3), m); return np.concatenate([z[9:], a.ravel()])
def rhs_var(t, y, m):
    q = y[:9].reshape(3, 3); a, H = acc_hess(q, m); P = y[18:].reshape(18, 18)
    out = np.empty_like(y); out[:9] = y[9:18]; out[9:18] = a.ravel()
    dP = np.empty((18, 18)); dP[:9] = P[9:]; dP[9:] = H@P[:9]; out[18:] = dP.ravel(); return out
def flow(z, m, T, rtol=1e-12, var=True):
    if var:
        y0 = np.concatenate([z, np.eye(18).ravel()])
        s = solve_ivp(rhs_var, (0, T), y0, args=(m,), method='DOP853', rtol=rtol, atol=rtol*1e-2)
        return s.y[:18, -1], s.y[18:, -1].reshape(18, 18)
    s = solve_ivp(lambda t, y: field(y, m), (0, T), z, method='DOP853', rtol=rtol, atol=rtol*1e-2); return s.y[:, -1], None
def rot3(n, th):
    n = np.asarray(n, float)/np.linalg.norm(n); K = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
    return np.eye(3)+np.sin(th)*K+(1-np.cos(th))*K@K
def Rbig(n, th): return np.kron(np.eye(6), rot3(n, th))
def gen(n):
    n = np.asarray(n, float)/np.linalg.norm(n); K = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]]); return np.kron(np.eye(6), K)
def energy(z, m):
    q = z[:9].reshape(3, 3); v = z[9:].reshape(3, 3)
    return 0.5*np.sum(m[:, None]*v*v)-sum(m[i]*m[j]/np.linalg.norm(q[i]-q[j]) for i, j in PAIRS)
def gradE(z, m):
    a, _ = acc_hess(z[:9].reshape(3, 3), m); mm = np.repeat(m, 3); return np.concatenate([-mm*a.ravel(), mm*z[9:]])
def angmom(z, m):
    q = z[:9].reshape(3, 3); v = z[9:].reshape(3, 3); return np.sum(m[:, None]*np.cross(q, v), 0)
def gradJ(z, m, e):
    """gradient of J.e = sum m e.(q x v) = sum m q.(v x e) = sum m v.(e x q)"""
    q = z[:9].reshape(3, 3); v = z[9:].reshape(3, 3)
    return np.concatenate([(m[:, None]*np.cross(v, e)).ravel(), (m[:, None]*np.cross(e, q)).ravel()])
def combasis(m):
    c = np.zeros((6, 18))
    for k in range(3): c[k, k:9:3] = m; c[3+k, 9+k::3] = m
    return np.linalg.svd(c)[2][6:].T              # 18 x 12, orthonormal, spans {sum m dq = 0, sum m dv = 0}
def newton(z, tau, n, theta, m, E0, tol=1e-11, itmax=12, verbose=False):
    zref = z.copy(); G = gen(n); nn = np.asarray(n, float)/np.linalg.norm(n)
    eperp = np.linalg.svd(nn[None])[2][1:]
    for it in range(itmax):
        ze, M = flow(z, m, tau); R = Rbig(n, -theta)
        F = [R@ze-z]; Jz = [R@M-np.eye(18)]; Jt = [R@field(ze, m)]
        for k in range(3):
            g = np.zeros(18); g[k:9:3] = m; F.append([g@z]); Jz.append(g[None]); Jt.append([0.])
            g = np.zeros(18); g[9+k::3] = m; F.append([g@z]); Jz.append(g[None]); Jt.append([0.])
        F.append([energy(z, m)-E0]); Jz.append(gradE(z, m)[None]); Jt.append([0.])
        for g in (G@zref, field(zref, m)):
            g = g/np.linalg.norm(g); F.append([g@(z-zref)]); Jz.append(g[None]); Jt.append([0.])
        # J parallel to n (implied by the equation for theta != 0; written out because without these two rows the
        # Jacobian has singular values O(theta^2) -- nilpotent block of the rotations orthogonal to n -- and Newton fails)
        Jv = angmom(z, m)
        for e in eperp:
            F.append([Jv@e]); Jz.append(gradJ(z, m, e)[None]); Jt.append([0.])
        F = np.concatenate([np.atleast_1d(f) for f in F]); nF = np.linalg.norm(F)
        if verbose: print('   newton', it, nF)
        if nF < tol: return z, tau, nF, M
        Jac = np.hstack([np.vstack(Jz), np.concatenate([np.atleast_1d(j) for j in Jt])[:, None]])
        d = np.linalg.lstsq(Jac, -F, rcond=1e-13)[0]; z = z+d[:18]; tau = tau+d[18]
    return z, tau, nF, M
def multipliers(M, n, theta, m):
    """reduced multipliers: eigenvalues of R(-theta) M on the centre-of-mass-free space, minus {1 x4, e^{+-i theta}}."""
    Q = combasis(m); A = Q.T@Rbig(n, -theta)@M@Q
    ev = list(np.linalg.eigvals(A)); removed = []
    for tgt in [1.0]*4+[np.exp(1j*theta), np.exp(-1j*theta)]:
        k = int(np.argmin([abs(e-tgt) for e in ev])); removed.append(abs(ev[k]-tgt)); ev.pop(k)
    return np.array(ev), max(removed)
def eight():
    vx, vy = 0.3471168881189269, 0.5327249453880302
    z = np.array([-1, 0, 0, 1, 0, 0, 0, 0, 0, vx, vy, 0, vx, vy, 0, -2*vx, -2*vy, 0], float); return z, 6.3259139829262117
