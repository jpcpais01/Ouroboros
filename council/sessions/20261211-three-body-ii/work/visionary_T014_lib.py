"""VISIONARY T014 library: eights of the planar three-body problem with U = sum m_i m_j / r^alpha,
parametrised by their MASS SHARES.  Period T fixed (scaling gauge), absolute periodic (theta = 0).
Coordinates (dual pair, u.s = xi*x + eta*y):
    x  = s_3 - smean,  y = (s_1 - s_2)/2          (shares; smean = (4+alpha)/(6 alpha) = 5/6 for Newton)
    xi = ln m_3 - (ln m_1 + ln m_2)/2,  eta = ln(m_1/m_2),   ln m_1 + ln m_2 + ln m_3 = 0.
First law at fixed theta:  d ln T* = -(...)   =>   d ln T* = x d xi + y d eta   on the family."""
import numpy as np, ctypes, os
_lib = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'visionary_T014_flow.so'))
_dp = ctypes.POINTER(ctypes.c_double)
_lib.flow.argtypes = [_dp, _dp, ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.c_int, _dp, _dp, _dp]
T0 = 6.32591398; NSTEP = 1500
def cflow(Y0, m, al=1.0, T=T0, N=None, tg=False):
    Y0 = np.ascontiguousarray(Y0, float); m = np.ascontiguousarray(m, float)
    yT = np.zeros(12); W = np.zeros(6); tang = np.zeros(180)
    _lib.flow(Y0.ctypes.data_as(_dp), m.ctypes.data_as(_dp), al, T, N or NSTEP, int(tg), yT.ctypes.data_as(_dp), W.ctypes.data_as(_dp), tang.ctypes.data_as(_dp))
    return yT, W, tang.reshape(12, 15)
def masses(xi, eta): return np.exp(np.array([-xi/3 + eta/2, -xi/3 - eta/2, 2*xi/3]))
def full(y, m):
    q1, q2, v1, v2 = y[0:2], y[2:4], y[4:6], y[6:8]
    return np.concatenate([q1, q2, -(m[0]*q1 + m[1]*q2)/m[2], v1, v2, -(m[0]*v1 + m[1]*v2)/m[2]])
IDX = [0, 1, 2, 3, 6, 7, 8, 9]
def dfull(y, m):
    """d full / d y (12x8) and d full / d m (12x3)"""
    Y = full(y, m); E = np.zeros((12, 8)); Dm = np.zeros((12, 3))
    for a, i in enumerate(IDX): E[i, a] = 1.0
    for b in range(2):
        E[4+b, 0+b] = -m[0]/m[2]; E[4+b, 2+b] = -m[1]/m[2]; E[10+b, 4+b] = -m[0]/m[2]; E[10+b, 6+b] = -m[1]/m[2]
        Dm[4+b, 0] = -y[0+b]/m[2]; Dm[4+b, 1] = -y[2+b]/m[2]; Dm[4+b, 2] = -Y[4+b]/m[2]
        Dm[10+b, 0] = -y[4+b]/m[2]; Dm[10+b, 1] = -y[6+b]/m[2]; Dm[10+b, 2] = -Y[10+b]/m[2]
    return E, Dm
def energy_L(Y, m, al=1.0):
    q = Y[:6].reshape(3, 2); v = Y[6:].reshape(3, 2)
    K = 0.5*np.sum(m*np.sum(v*v, axis=1))
    U = sum(m[i]*m[j]/np.linalg.norm(q[i]-q[j])**al for i in range(3) for j in range(i+1, 3))
    return K - U, np.sum(m*(q[:, 0]*v[:, 1] - q[:, 1]*v[:, 0]))
def shares(y, m, al=1.0, T=T0, N=None):
    Y = full(y, m); yT, W, _ = cflow(Y, m, al, T, N); E, L = energy_L(Y, m, al)
    return (2-al)*(W[:3] + W[3:])/T/(2*al*abs(E))
def xy(y, m, al=1.0, T=T0):
    s = shares(y, m, al, T); return np.array([s[2] - (4+al)/(6*al), 0.5*(s[0]-s[1])])
def gauge_rows(yref, m, al=1.0):
    """time-shift and rotation generators at yref, in the reduced 8 coordinates"""
    Y = full(yref, m); q = Y[:6].reshape(3, 2); a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j]-q[i]; a[i] += m[j]*al*d/np.dot(d, d)**(0.5*al+1)
    X = np.concatenate([yref[4:8], a[0], a[1]])
    Jm = np.array([[0, -1.], [1, 0]]); R = np.concatenate([Jm@yref[0:2], Jm@yref[2:4], Jm@yref[4:6], Jm@yref[6:8]])
    return X/np.linalg.norm(X), R/np.linalg.norm(R)
def closure_jac(y, m, al=1.0, T=T0):
    """residual F (8), dF/dy (8x8), dF/dm (8x3), full monodromy (12x12)"""
    Y = full(y, m); yT, W, tang = cflow(Y, m, al, T, tg=True)
    E, Dm = dfull(y, m)
    F = yT[IDX] - y
    Jy = (tang[:, :12]@E)[IDX] - np.eye(8)
    Jm = (tang[:, :12]@Dm + tang[:, 12:])[IDX]
    return F, Jy, Jm, tang[:, :12]
DU = np.array([[-1/3, 0.5], [-1/3, -0.5], [2/3, 0.0]])        # d (ln m) / d (xi, eta)
def solve_masses(y, xi, eta, al=1.0, T=T0, it=30, tol=3e-13):
    """periodic orbit at given masses (rank-6 Gauss-Newton with gauge rows)"""
    m = masses(xi, eta); yref = y.copy()
    for _ in range(it):
        F, Jy, Jm, M = closure_jac(y, m, al, T)
        if np.linalg.norm(F) < tol: break
        X, R = gauge_rows(yref, m, al)
        A = np.vstack([Jy, X, R]); b = np.concatenate([-F, [-X@(y-yref), -R@(y-yref)]])
        y = y + np.linalg.lstsq(A, b, rcond=1e-9)[0]
    return y, np.linalg.norm(F)
def solve_shares(w, target, al=1.0, T=T0, it=30, tol=1e-12, verbose=False):
    """w = (y[8], xi, eta): periodic orbit whose shares are target = (x, y).  Returns w, residuals, sigma_min of the Jacobian."""
    w = w.copy(); yref = w[:8].copy(); smin = np.nan
    for k in range(it):
        y = w[:8]; m = masses(w[8], w[9])
        F, Jy, Jm, M = closure_jac(y, m, al, T)
        g = xy(y, m, al, T) - target
        if verbose: print("   it %d  |F|=%.1e  |g|=%.1e" % (k, np.linalg.norm(F), np.linalg.norm(g)))
        if np.linalg.norm(F) < tol and np.linalg.norm(g) < tol: break
        X, R = gauge_rows(yref, m, al)
        A = np.zeros((12, 10))
        A[:8, :8] = Jy; A[:8, 8:] = (Jm*m)@DU
        A[8, :8] = X; A[9, :8] = R
        h = 1e-7
        for c in range(10):
            e = np.zeros(10); e[c] = h
            wp, wm = w+e, w-e
            A[10:, c] = (xy(wp[:8], masses(wp[8], wp[9]), al, T) - xy(wm[:8], masses(wm[8], wm[9]), al, T))/(2*h)
        b = np.concatenate([-F, [-X@(y-yref), -R@(y-yref)], -g])
        sv = np.linalg.svd(A, compute_uv=False); smin = sv[-1]
        w = w + np.linalg.lstsq(A, b, rcond=1e-12)[0]
    return w, np.linalg.norm(F), np.linalg.norm(g), smin
def observe(w, al=1.0, T=T0):
    y = w[:8]; m = masses(w[8], w[9]); Y = full(y, m)
    F, Jy, Jm, M = closure_jac(y, m, al, T)
    E, L = energy_L(Y, m, al); s = shares(y, m, al, T)
    t1s, t2s = np.trace(M) - 8, np.trace(M@M) - 8 + 4            # t1+t2, t1^2+t2^2
    d = np.sqrt(max(2*t2s - t1s**2, 0.0)); ta, tb = (t1s + d)/2, (t1s - d)/2      # ta: the one near +2 (mode 1)
    return dict(xi=w[8], eta=w[9], m=m, E=E, L=L, Ts=T*abs(E)**((2+al)/(2*al)), s=s,
                x=s[2]-(4+al)/(6*al), y=0.5*(s[0]-s[1]), ssum=s.sum(), t1=ta, t2=tb, res=np.linalg.norm(F), M=M)
x1 = np.array([-0.97000436, 0.24308753]); v3 = np.array([0.93240737, 0.86473146])
Y_EIGHT = np.concatenate([x1, -x1, -v3/2, -v3/2])

def moore(al=1.0, T=T0):
    """Moore's eight at exponent al and equal masses, found as THE orbit with shares (0, 0): this is a regular problem
    for every al near 1 (plain Newton at fixed equal masses falls onto a Simo eight when |al - al*| is small)."""
    w = np.concatenate([Y_EIGHT, [0.0, 0.0]]); a = 1.0
    while True:
        a = al if abs(al - a) <= 0.002 else a + 0.002*np.sign(al - a)
        w, rF, rg, smin = solve_shares(w, np.zeros(2), a, T)
        if a == al: break
    assert abs(w[8]) < 1e-10 and abs(w[9]) < 1e-10, w[8:]
    w[8:] = 0.0
    return w, rF
