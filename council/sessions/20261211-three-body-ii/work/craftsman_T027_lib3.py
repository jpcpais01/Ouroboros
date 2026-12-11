"""CRAFTSMAN T027 library: spatial three-body problem with the regularised integrator craftsman_T027_var3.c (LogH + Yoshida-8,
exact 18x18 tangent map), and everything needed to TEST the tumbling law (HERETIC T025) on a planar L=0 periodic orbit:
  tensor(z0,T0,m,M0)      full tumbling tensor frak B (3x3) from the bordered system  (M-1)Y_b = sum_a B_ab X_a - tau_b X_H,
                          dJ(Y_b)=e_b, dH(Y_b)=0   (monodromy form; no assumption that frak B is invertible)
  pred(M0,...)            reduced planar map P_red (4x4) at J=0
  newton(z,tau,n,theta..) relative periodic orbit Phi_tau z = R_n(theta) z at fixed energy
  reduced(M,z,n,theta,m)  the 6x6 reduced map at fixed E and J (ker dH cap ker dJ mod X_H, X_n): tumbling pair + 4 shape multipliers
State z = (q1,q2,q3,v1,v2,v3) in R^18."""
import ctypes, os, numpy as np
_here = os.path.dirname(os.path.abspath(__file__))
_so = os.path.join(_here, 'craftsman_T027_var3.so')
if not os.path.exists(_so): os.system(f"gcc -O3 -shared -fPIC -o {_so} {os.path.join(_here,'craftsman_T027_var3.c')} -lm")
_lib = ctypes.CDLL(_so); _dp = ctypes.POINTER(ctypes.c_double)
_lib.flow3.argtypes = [_dp, _dp, ctypes.c_double, ctypes.c_double, ctypes.c_int, _dp, _dp, _dp]
def _p(a): return a.ctypes.data_as(_dp)
PAIRS = ((0, 1), (0, 2), (1, 2))
def flow(z, m, T, h=0.01, tan=True):
    z = np.ascontiguousarray(z, float); m = np.ascontiguousarray(m, float)
    ze = np.zeros(18); M = np.zeros(324); info = np.zeros(3)
    _lib.flow3(_p(z), _p(m), h, T, 1 if tan else 0, _p(ze), _p(M), _p(info))
    if info[2] < 0: raise RuntimeError('flow3: step limit (collision or runaway)')
    return ze, (M.reshape(18, 18) if tan else None), info
def field(z, m):
    q = z[:9].reshape(3, 3); a = np.zeros((3, 3))
    for i, j in PAIRS:
        d = q[j]-q[i]; r3 = (d@d)**1.5; a[i] += m[j]*d/r3; a[j] -= m[i]*d/r3
    return np.concatenate([z[9:], a.ravel()])
def hat(n): return np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]], float)
def rot3(rho):
    rho = np.asarray(rho, float); th = np.linalg.norm(rho)
    if th < 1e-300: return np.eye(3)
    K = hat(rho/th); return np.eye(3)+np.sin(th)*K+(1-np.cos(th))*K@K
def Rbig(rho): return np.kron(np.eye(6), rot3(rho))
def gen(n): return np.kron(np.eye(6), hat(np.asarray(n, float)))
def energy(z, m):
    q = z[:9].reshape(3, 3); v = z[9:].reshape(3, 3)
    return 0.5*np.sum(m[:, None]*v*v)-sum(m[i]*m[j]/np.linalg.norm(q[i]-q[j]) for i, j in PAIRS)
def gradE(z, m):
    f = field(z, m); mm = np.repeat(m, 3); return np.concatenate([-mm*f[9:], mm*z[9:]])
def angmom(z, m):
    q = z[:9].reshape(3, 3); v = z[9:].reshape(3, 3); return np.sum(m[:, None]*np.cross(q, v), 0)
def gradJ(z, m, e):
    q = z[:9].reshape(3, 3); v = z[9:].reshape(3, 3)
    return np.concatenate([(m[:, None]*np.cross(v, e)).ravel(), (m[:, None]*np.cross(e, q)).ravel()])
def comrows(m):
    c = np.zeros((6, 18))
    for k in range(3): c[k, k:9:3] = m; c[3+k, 9+k::3] = m
    return c
def nullspace(Arows):
    u, s, vt = np.linalg.svd(Arows); r = int(np.sum(s > 1e-10*s[0])); return vt[r:].T
def sympl_defect(M, m):
    mm = np.repeat(m, 3); Om = np.block([[np.zeros((9, 9)), np.diag(mm)], [-np.diag(mm), np.zeros((9, 9))]])
    return np.abs(M.T@Om@M-Om).max()/max(1.0, np.abs(M).max())
def omega(u, w, m):
    mm = np.repeat(m, 3); return np.sum(mm*(u[:9]*w[9:]-u[9:]*w[:9]))

def newton(z, tau, n, theta, m, E0, h=0.01, tol=1e-11, itmax=14, verbose=False):
    """Phi_tau(z) = R_n(theta) z, energy E0, centre of mass at rest, two phase conditions, J parallel to n."""
    zref = z.copy(); nn = np.asarray(n, float)/np.linalg.norm(n); G = gen(nn); eperp = np.linalg.svd(nn[None])[2][1:]
    C = comrows(m); nF = np.inf; M = None
    for it in range(itmax):
        ze, M, info = flow(z, m, tau, h); R = Rbig(-theta*nn)
        F = [R@ze-z, C@z, [energy(z, m)-E0]]; Jz = [R@M-np.eye(18), C, gradE(z, m)[None]]; Jt = [R@field(ze, m), np.zeros(6), [0.]]
        for g in (G@zref, field(zref, m)):
            g = g/np.linalg.norm(g); F.append([g@(z-zref)]); Jz.append(g[None]); Jt.append([0.])
        Jv = angmom(z, m)
        for e in eperp: F.append([Jv@e]); Jz.append(gradJ(z, m, e)[None]); Jt.append([0.])
        F = np.concatenate([np.atleast_1d(f) for f in F]); nF = np.linalg.norm(F)
        if verbose: print('   newton', it, nF)
        if nF < tol: return z, tau, nF, M
        Jac = np.hstack([np.vstack(Jz), np.concatenate([np.atleast_1d(j) for j in Jt])[:, None]])
        d = np.linalg.lstsq(Jac, -F, rcond=1e-13)[0]
        if np.linalg.norm(d) > 0.3*np.linalg.norm(z): return z, tau, np.inf, M
        z = z+d[:18]; tau = tau+d[18]
    return z, tau, nF, M

def tensor(z0, m, M0):
    """frak B (3x3), the period shifts tau_b, the tangents Y_b (columns) and the residual of the bordered system."""
    XH = field(z0, m); X = [gen(np.eye(3)[a])@z0 for a in range(3)]; C = comrows(m)
    A = np.zeros((18+6+4, 18+4)); A[:18, :18] = M0-np.eye(18)
    for a in range(3): A[:18, 18+a] = -X[a]
    A[:18, 21] = XH; A[18:24, :18] = C
    for b in range(3): A[24+b, :18] = gradJ(z0, m, np.eye(3)[b])
    A[27, :18] = gradE(z0, m)
    # row scaling so that the constraint rows weigh like the closure rows
    Bt = np.zeros((3, 3)); taus = np.zeros(3); Y = np.zeros((18, 3)); res = 0
    for b in range(3):
        rhs = np.zeros(28); rhs[24+b] = 1
        sol, *_ = np.linalg.lstsq(A, rhs, rcond=1e-12)
        res = max(res, np.linalg.norm(A@sol-rhs)); Bt[:, b] = sol[18:21]; taus[b] = sol[21]; Y[:, b] = sol[:18]
    return Bt, taus, Y, res

def pred_planar(z0, m, M0):
    """P_red at J = 0: M0 on ker dH cap ker dJ (3 components) modulo span(X_H, X_1, X_2, X_3): 4x4."""
    rows = np.vstack([comrows(m), gradE(z0, m)[None]]+[gradJ(z0, m, np.eye(3)[b])[None] for b in range(3)])
    W = nullspace(rows)                                           # 18 x 8
    S = np.array([field(z0, m)]+[gen(np.eye(3)[a])@z0 for a in range(3)]).T
    Sw = np.linalg.lstsq(W, S, rcond=None)[0]                     # coordinates of S in W
    Qc = nullspace(Sw.T)                                          # 8 x 4 complement of S inside W
    return Qc.T@(W.T@M0@W)@Qc

def reduced(M, z, n, theta, m):
    """6x6 reduced map of a relative periodic orbit with J parallel to n (J != 0)."""
    nn = np.asarray(n, float)/np.linalg.norm(n)
    rows = np.vstack([comrows(m), gradE(z, m)[None]]+[gradJ(z, m, np.eye(3)[b])[None] for b in range(3)])
    W = nullspace(rows)                                           # 18 x 8
    S = np.array([field(z, m), gen(nn)@z]).T
    Sw = np.linalg.lstsq(W, S, rcond=None)[0]
    Qc = nullspace(Sw.T)                                          # 8 x 6
    A = Rbig(-theta*nn)@M
    leak = np.linalg.norm(A@W-W@(W.T@A@W))/np.linalg.norm(A@W)     # invariance of W (should be ~ 0)
    return Qc.T@(W.T@A@W)@Qc, leak

def planar_state(x12):
    """(x1,y1,x2,y2,x3,y3,vx1,...) -> 18-state in the plane z = 0"""
    z = np.zeros(18)
    for i in range(3): z[3*i:3*i+2] = x12[2*i:2*i+2]; z[9+3*i:9+3*i+2] = x12[6+2*i:6+2*i+2]
    return z
def euler_ic(vx, vy, m3=1.0):
    return planar_state(np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx/m3, -2*vy/m3], float))
