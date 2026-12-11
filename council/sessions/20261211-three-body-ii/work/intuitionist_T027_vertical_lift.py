r"""INTUITIONIST T027.  The planar rotating family seen from the VERTICAL Hessian: the Morse-Bott picture of the tumbling law.

Claim tested (unification of Law K and the tumbling law, section 3 of the turn):
 the reduced action on body rotation vectors is  F(vartheta) = A_0 + (1/2) vartheta . frakB^{-1} vartheta + ...;
 on the rotating eights (twist theta about the normal) the two tilt zero modes of the eight's vertical Hessian are lifted to
     theta^2 ( B_rot^{-1} - kappa ) c = lambda ( \oint G dt ) c ,      G = sum m q q^T ,  kappa = L/theta = 1/chi ,
 so (eight: 1/b = (-0.224, +0.604), kappa = -0.0614) one goes negative, one positive:
     vertical index  5  ->  6 ,   3D index  7 -> 8 .
Everything is computed from the vertical variational equation  zeta_i'' = sum_j m_j (zeta_j - zeta_i)/r_ij^3  only.
"""
import numpy as np, json, os, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.linalg import eigh
here = os.path.dirname(os.path.abspath(__file__))
m = np.ones(3)
P = np.array([[1., 0.], [0., 1.], [-m[0]/m[2], -m[1]/m[2]]])       # zeta = P eta, sum m zeta = 0
Kd = P.T@np.diag(m)@P; Kdi = np.linalg.inv(Kd)
PAIRS = ((0, 1), (0, 2), (1, 2))

def acc(q):
    a = np.zeros((3, 2))
    for i, j in PAIRS:
        d = q[j]-q[i]; r3 = (d@d)**1.5; a[i] += m[j]*d/r3; a[j] -= m[i]*d/r3
    return a
def Wmat(q):
    W = np.zeros((3, 3))                                           # zeta.W zeta = sum_{i<j} m_i m_j (zeta_i-zeta_j)^2/r^3
    for i, j in PAIRS:
        d = q[j]-q[i]; w = m[i]*m[j]/(d@d)**1.5
        W[i, i] += w; W[j, j] += w; W[i, j] -= w; W[j, i] -= w
    return P.T@W@P
def rhs(t, y, lams):
    q = y[:6].reshape(3, 2); out = np.empty_like(y); out[:6] = y[6:12]; out[6:12] = acc(q).ravel()
    Wr = Wmat(q); k = 12
    for lam in lams:                                               # eta'' = -Kd^{-1}(W + lam Kd) eta
        Y = y[k:k+16].reshape(4, 4); dY = np.empty((4, 4)); dY[:2] = Y[2:]; dY[2:] = -(Kdi@Wr+lam*np.eye(2))@Y[:2]
        out[k:k+16] = dY.ravel(); k += 16
    return out
def monos(x0, tau, lams, rtol=1e-12, dense=False, t_eval=None):
    y0 = np.concatenate([x0]+[np.eye(4).ravel() for _ in lams])
    s = solve_ivp(rhs, (0, tau), y0, args=(lams,), method='DOP853', rtol=rtol, atol=rtol*1e-2, t_eval=t_eval)
    if t_eval is not None: return s
    return [s.y[12+16*k:28+16*k, -1].reshape(4, 4) for k in range(len(lams))]
def D(lam, x0, tau): return np.linalg.det(monos(x0, tau, [lam])[0]-np.eye(4))

def vertical_index_ode(x0, tau, nt=6000):
    """Morse index of the periodic vertical problem = (#conjugate instants of t=0 in (0,tau)) + neg(S),
       S = C + (D-1) B^{-1} (1-A)  (Theorem P of T024, steps 1-3), in coordinates (eta, pi = Kd eta')."""
    ts = np.linspace(0, tau, nt+1); s = monos(x0, tau, [0.0], t_eval=ts)
    dets = []; smin = []
    for k in range(1, nt+1):
        Y = s.y[12:28, k].reshape(4, 4); Bk = Y[:2, 2:]@Kdi          # eta(t) = A eta0 + B pi0
        dets.append(np.linalg.det(Bk)); smin.append(np.linalg.svd(Bk, compute_uv=False)[-1])
    dets = np.array(dets); conj = int(np.sum(dets[1:]*dets[:-1] < 0))
    # a double conjugate instant would show as |det| touching 0 without sign change: report the smallest local minimum of the
    # second singular value at sign-change-free minima (diagnostic only)
    Y = s.y[12:28, -1].reshape(4, 4); A = Y[:2, :2]; B = Y[:2, 2:]@Kdi; C = Kd@Y[2:, :2]; Dm = Kd@Y[2:, 2:]@Kdi
    S = C+(Dm-np.eye(2))@np.linalg.inv(B)@(np.eye(2)-A); S = (S+S.T)/2
    return conj, np.linalg.eigvalsh(S), dets[-1]

def vertical_index_grid(x0, tau, N):
    """independent: discretised vertical Hessian on a uniform periodic grid (2N unknowns); eigenvalues / h."""
    ts = np.linspace(0, tau, N, endpoint=False); s = monos(x0, tau, [], t_eval=ts); h = tau/N
    H = np.zeros((2*N, 2*N))
    for k in range(N):
        k1 = (k+1) % N; a = slice(2*k, 2*k+2); b = slice(2*k1, 2*k1+2)
        H[a, a] += Kd/h; H[b, b] += Kd/h; H[a, b] -= Kd/h; H[b, a] -= Kd/h
        H[a, a] -= h*Wmat(s.y[:6, k].reshape(3, 2))
    Mh = np.kron(np.eye(N), Kd)*h                                  # L2 mass matrix: generalised problem H v = lam Mh v
    return eigh(H, Mh, eigvals_only=True, subset_by_index=[0, 11])

def tilt_tensor(x0, tau):
    """B_c with  (V-1)(c,p) = (B_c p, 0)  at theta = 0, from the vertical monodromy; and Gram = oint G dt."""
    V = monos(x0, tau, [0.0])[0]
    q = x0[:6].reshape(3, 2); v = x0[6:].reshape(3, 2)
    G = sum(m[i]*np.outer(q[i], q[i]) for i in range(3)); Gi = np.linalg.inv(G)
    Pinv = np.linalg.solve(Kd, P.T@np.diag(m))                     # eta from zeta
    T = np.zeros((4, 4))                                           # (c,p) -> (eta, eta')
    for a in range(2):
        e = np.eye(2)[a]
        T[:2, a] = Pinv@(q@e); T[2:, a] = Pinv@(v@e)               # zeta = c.q, zeta' = c.q'
        T[2:, 2+a] = Pinv@(q@(Gi@e))                               # zeta' = (G^{-1}p).q
    N = np.linalg.solve(T, (V-np.eye(4))@T)
    ts = np.linspace(0, tau, 4001); s = monos(x0, tau, [], t_eval=ts)
    Gt = np.array([sum(m[i]*np.outer(s.y[2*i:2*i+2, k], s.y[2*i:2*i+2, k]) for i in range(3)) for k in range(len(ts))])
    Gram = np.trapezoid(Gt, ts, axis=0)
    return N, Gram

def shift(x0, t0):
    """the same orbit started t0 later (the eight's catalogue point is a syzygy, where the tilt chart is singular)"""
    return solve_ivp(rhs, (0, t0), x0, args=([],), method='DOP853', rtol=1e-13, atol=1e-15).y[:, -1]
T0 = 0.37
if __name__ == "__main__":
    fam = json.load(open(os.path.join(here, 'craftsman_T013_roteight.json')))
    o = fam[0]; x0 = shift(np.array(o['x']), T0); tau = o['T']; E = o['E']
    N, Gram = tilt_tensor(x0, tau)
    print("eight: (V-1) in (c,p) coordinates (should be [[0,B_c],[0,0]]):"); print(np.array2string(N, precision=8, suppress_small=True))
    Bc = (N[:2, 2:]+N[:2, 2:].T)/2; Jr = np.array([[0., -1.], [1., 0.]])
    Brot = Jr.T@Bc@Jr
    print("eigenvalues of B (unstarred): ", np.linalg.eigvalsh(Bc), "  starred:", np.linalg.eigvalsh(Bc)/np.sqrt(-E),
          "  (VISIONARY T023: -3.93485153, +1.46001278)")
    kappa = fam[1]['Ls']/np.sqrt(-fam[1]['E'])/fam[1]['theta']
    print(f"kappa = L/theta at the smallest theta of the family = {kappa:.8f}   (1/chi = {1/(-14.36405130590127*np.sqrt(-E)):.8f})")
    kappa = 1/(-14.36405130590127*np.sqrt(-E))
    Hred = np.linalg.inv(Brot)-kappa*np.eye(2)
    pred, vec = eigh(Hred, Gram)
    print("Gram = oint G dt:"); print(Gram)
    print("PREDICTED lifted eigenvalues  lambda/theta^2 =", pred, "  (generalised eigenvalues of B_rot^{-1}-kappa against oint G)")
    print("  eigen-directions c (columns):"); print(vec/np.linalg.norm(vec, axis=0))
    print()
    conj, Sev, dB = vertical_index_ode(x0, tau)
    print(f"eight, theta=0: vertical conj instants {conj}, eig S = {Sev}, det B(tau) = {dB:.3e}  => index = {conj + int(np.sum(Sev < -1e-7))} (+ nullity {int(np.sum(abs(Sev) < 1e-7))})")
    for Ng in (1500, 3000):
        print(f"   grid N={Ng}: lowest generalised eigenvalues", np.array2string(vertical_index_grid(x0, tau, Ng)[:9], precision=6, max_line_width=200))
    print()
    print(" theta      lam_-/theta^2   lam_+/theta^2   | conj  eig(S)                      vertical index | (2-c)/theta^2")
    for k in (1, 2, 3, 4, 5, 6, 8, 10, 14, 18):
        o = fam[k]; x0 = shift(np.array(o['x']), T0); tau = o['T']; th = o['theta']
        f = lambda lam: D(lam, x0, tau)
        lo = brentq(f, 3*pred[0]*th*th, 0.2*pred[0]*th*th, xtol=1e-14, rtol=1e-10)
        hi = brentq(f, 0.2*pred[1]*th*th, 3*pred[1]*th*th, xtol=1e-14, rtol=1e-10)
        conj, Sev, dB = vertical_index_ode(x0, tau)
        ind = conj+int(np.sum(Sev < 0))
        V = monos(x0, tau, [0.0])[0]; c2 = np.trace(V)-2*np.cos(th)
        print(f" {th:.5f}   {lo/th**2:+.7f}     {hi/th**2:+.7f}    |  {conj}    {np.array2string(Sev, precision=5)}   {ind}   | {(2-c2)/th**2:.6f}", flush=True)
    print("predicted limits:            ", pred)
