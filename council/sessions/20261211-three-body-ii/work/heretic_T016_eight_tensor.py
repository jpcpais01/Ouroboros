r"""HERETIC T016: the full 3x3 tumbling tensor of the figure-eight, three ways, and the finite-part formula.

 (a) 3D monodromy M (18x18, variational equations) of the planar eight at a non-syzygy base point.
     For b = x,y,z solve (M-1) Y_b = X_{R_b} (generator of rotation about axis b).  With j_b = dJ(Y_b) in R^3,
     the tensor BB defined by  "an orbit with angular momentum J returns after one period rotated by the vector BB J"
     is  BB = [j_x j_y j_z]^{-1}.   Block form expected: diag(B (2x2, in-plane), chi_L (planar)).
 (b) B from the Hadamard finite part  f.p. \oint Ih^{-1} dt,  Ih = in-plane inertia tensor (no variational equations).
 (c) chi* = chi_L/|E|^{1/2} against the four members' value dtheta/dL* = -14.364 (T002-T005).
"""
import numpy as np, sys
from scipy.integrate import solve_ivp, quad
np.set_printoptions(precision=6, suppress=True, linewidth=150)
m = np.ones(3)
def acc(q):
    a = np.zeros_like(q)
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j]-q[i]; a[i] += m[j]*d/np.dot(d, d)**1.5
    return a
def jac(q):
    D = q.shape[1]; Jm = np.zeros((3, D, 3, D))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j]-q[i]; r2 = np.dot(d, d)
                blk = m[j]*(np.eye(D)/r2**1.5 - 3*np.outer(d, d)/r2**2.5)
                Jm[i, :, j, :] += blk; Jm[i, :, i, :] -= blk
    return Jm.reshape(3*D, 3*D)
def rhs(t, Y, D=3, var=True):
    n = 3*D; q = Y[:n].reshape(3, D); v = Y[n:2*n]
    out = [v, acc(q).ravel()]
    if var:
        Phi = Y[2*n:].reshape(2*n, 2*n); A = np.zeros((2*n, 2*n)); A[:n, n:] = np.eye(n); A[n:, :n] = jac(q)
        out.append((A @ Phi).ravel())
    return np.concatenate(out)
def flow(x, T, D=3, var=False, tol=1e-13, dense=False):
    n2 = 6*D; Y0 = np.concatenate([x, np.eye(n2).ravel()]) if var else x
    s = solve_ivp(rhs, [0, T], Y0, args=(D, var), method='DOP853', rtol=tol, atol=tol, dense_output=dense)
    if dense: return s
    return (s.y[:n2, -1], s.y[n2:, -1].reshape(n2, n2)) if var else s.y[:, -1]
def angmom(x):
    q = x[:9].reshape(3, 3); v = x[9:].reshape(3, 3); return np.sum(m[:, None]*np.cross(q, v), axis=0)
def dJ(x, Y):   # derivative of J at x in direction Y
    q = x[:9].reshape(3, 3); v = x[9:].reshape(3, 3); dq = Y[:9].reshape(3, 3); dv = Y[9:].reshape(3, 3)
    return np.sum(m[:, None]*(np.cross(dq, v)+np.cross(q, dv)), axis=0)
def XR(x, b):
    e = np.zeros(3); e[b] = 1; q = x[:9].reshape(3, 3); v = x[9:].reshape(3, 3)
    return np.concatenate([np.cross(e, q).ravel(), np.cross(e, v).ravel()])
def energy(x):
    q = x[:9].reshape(3, 3); v = x[9:].reshape(3, 3)
    return 0.5*np.sum(m[:, None]*v*v) - sum(m[i]*m[j]/np.linalg.norm(q[i]-q[j]) for i in range(3) for j in range(i+1, 3))

def eight_state(t0):
    a, b, T = 0.3471168881, 0.5327249454, 6.3259139829        # Li-Liao I.A_1 (session I data)
    x = np.array([-1, 0, 0, 1, 0, 0, 0, 0, 0, a, b, 0, a, b, 0, -2*a, -2*b, 0], float)
    return flow(x, t0), T

def tensor(x0, T):
    xT, M = flow(x0, T, var=True)
    N = M - np.eye(18)
    cols = []; res = []
    for b in range(3):
        Y, *_ = np.linalg.lstsq(N, XR(x0, b), rcond=1e-6)
        res.append(np.linalg.norm(N @ Y - XR(x0, b))); cols.append(Y)
    Jm = np.array([dJ(x0, Y) for Y in cols]).T     # columns j_b
    return np.linalg.inv(Jm), cols, M, np.linalg.norm(xT-x0), res

if __name__ == '__main__':
    t0 = 0.31
    x0, T = eight_state(t0); E = energy(x0)
    BB, Ys, M, clo, res = tensor(x0, T)
    print("base point t0=%.2f, closure %.1e, E=%.10f, |J|=%.1e, lstsq residuals %s" % (t0, clo, E, np.linalg.norm(angmom(x0)), np.array(res)))
    print("(a) tumbling tensor BB (rotation vector per period = BB J), from the 18x18 monodromy:\n", BB)
    print("    asymmetry %.1e" % (np.linalg.norm(BB-BB.T)/np.linalg.norm(BB)))
    w, V = np.linalg.eigh(0.5*(BB+BB.T))
    print("    principal values:", w, "\n    principal axes (columns):\n", V)
    print("    scale-invariant principal values BB/|E|^(1/2):", w/abs(E)**0.5)
    print("(c) planar chi* = BB_zz/|E|^(1/2) = %.4f   (members: dtheta/dL* = -14.364)" % (BB[2, 2]/abs(E)**0.5))
    # (b) finite part of the in-plane inverse inertia tensor
    s = solve_ivp(rhs, [0, T], x0, args=(3, False), method='DOP853', rtol=1e-13, atol=1e-13, dense_output=True)
    def XG(t):
        q = s.sol(t)[:9].reshape(3, 3)[:, :2]; return q, q.T @ (m[:, None]*q)
    def Ginv(t): return np.linalg.inv(XG(t)[1])
    def area(t):
        q = XG(t)[0]; return (q[1, 0]-q[0, 0])*(q[2, 1]-q[0, 1]) - (q[1, 1]-q[0, 1])*(q[2, 0]-q[0, 0])
    from scipy.optimize import brentq
    tt = np.linspace(0, T, 4001); dd = np.array([area(t) for t in tt])
    tk = [brentq(area, tt[i], tt[i+1], xtol=1e-14) for i in range(len(tt)-1) if dd[i]*dd[i+1] < 0]
    print("(b) syzygies in one period: %d at t-t0 =" % len(tk), np.array(tk))
    Pk = []
    for t in tk:
        h = 1e-4; G = XG(t)[1]; adj = np.array([[G[1, 1], -G[0, 1]], [-G[1, 0], G[0, 0]]])
        d2 = (np.linalg.det(XG(t+h)[1]) + np.linalg.det(XG(t-h)[1]) - 2*np.linalg.det(G))/h**2
        Pk.append(adj/(0.5*d2))
    def fp(eps):
        tot = np.zeros((2, 2)); ends = [0.0] + tk + [T]
        for a_, b_ in zip(ends[:-1], ends[1:]):
            lo = a_ + (eps if a_ > 0 else 0); hi = b_ - (eps if b_ < T else 0)
            mid = 0.5*(lo+hi)
            for (i, j) in ((0, 0), (0, 1), (1, 1)):
                f = lambda t: Ginv(t)[i, j]
                val = quad(f, lo, mid, limit=400, epsabs=1e-11, epsrel=1e-11, points=[lo+1e-3*k**2 for k in range(1, 6) if lo+1e-3*k**2 < mid])[0] \
                    + quad(f, mid, hi, limit=400, epsabs=1e-11, epsrel=1e-11, points=[hi-1e-3*k**2 for k in range(1, 6) if hi-1e-3*k**2 > mid])[0]
                tot[i, j] += val
                if i != j: tot[j, i] += val
        return tot - sum(2*P/eps for P in Pk)
    Fs = {}
    for eps in (4e-2, 2e-2, 1e-2, 5e-3):
        Fs[eps] = fp(eps); print("    eps=%.0e  excised integral minus sum 2 P_k/eps =" % eps, Fs[eps].ravel())
    F = 2*Fs[5e-3] - Fs[1e-2]      # the error is linear in eps (the excised regular part): one Richardson step
    print("    Richardson (eps -> 0): f.p. =", F.ravel())
    # physical tilt tensor: Theta = Jrot^T B Jrot J_h, with c = Jrot Theta
    Jr = np.array([[0., -1.], [1., 0.]])
    Bphys = Jr.T @ F @ Jr
    print("    Jrot^T (f.p.) Jrot =\n", Bphys, "\n    in-plane block of (a):\n", BB[:2, :2])
    print("    relative difference %.1e" % (np.linalg.norm(Bphys-BB[:2, :2])/np.linalg.norm(BB[:2, :2])))
    np.save('/tmp/hw/eight_BB.npy', BB)
