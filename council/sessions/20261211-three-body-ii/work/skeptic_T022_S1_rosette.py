"""SKEPTIC T022: Conjecture S1 (SCHOLAR T018 par. 5) in the case 'reduced system empty' (n = k), on TRUE periodic orbits.
System: one body in the plane, H = |p|^2/2 - r^(-alpha).  Symmetry fields X_H, X_J (commuting, omega(X_H,X_J) = dH(X_J) = 0).
Closed rosettes: q radial periods in p turns (apsidal angle 2 pi p/q).  Fields qdot and Jq are dependent exactly at the apsides:
nu = 2q per period.  Reduced system empty.  S1 predicts   ind + neg(b) = 2q,
ind = Morse index of the action on T-periodic loops in R^2, b = omega((M-1)u, v) on V/K (K = span(X_H, X_J)).
ind is computed two ways: (i) conjugate instants of a generic base point (+ neg S, which is 0 here because S = 0 when n = k);
(ii) for the smaller cases, negative eigenvalues of the Hessian of the discretised action.
My claim (proved in the turn): ind + neg(b) = nu whenever n = k, with b = f.p. oint G^{-1} dt."""
import numpy as np, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
J2 = np.array([[0., -1.], [1., 0.]])
def rhs(alpha):
    def f(t, y):
        q = y[:2]; p = y[2:4]; r2 = q@q; r = np.sqrt(r2)
        g = alpha*q/r**(alpha+2)                       # grad V,  V = -r^-alpha
        out = np.empty_like(y); out[:2] = p; out[2:4] = -g
        if len(y) > 4:
            Y = y[4:].reshape(4, 4)
            Hq = alpha*(np.eye(2)/r**(alpha+2) - (alpha+2)*np.outer(q, q)/r**(alpha+4))   # Hess V
            A = np.block([[np.zeros((2, 2)), np.eye(2)], [-Hq, np.zeros((2, 2))]])
            out[4:] = (A@Y).ravel()
        return out
    return f
def apsidal(alpha, v0):
    """start at an apocentre q=(1,0), p=(0,v0) (v0 below circular); return (radial period, angle advanced in one radial period).
    Integrate to the first pericentre (r rdot from - to +) with the polar angle as a fifth variable; double by symmetry."""
    f = rhs(alpha)
    def g(t, y):
        out = np.empty(5); out[:4] = f(t, y[:4]); out[4] = v0/(y[0]*y[0]+y[1]*y[1]); return out
    def ev(t, y): return y[0]*y[2]+y[1]*y[3]
    ev.direction = 1; ev.terminal = True
    sol = solve_ivp(g, [0, 500], [1, 0, 0, v0, 0], method='DOP853', rtol=1e-13, atol=1e-14, events=ev)
    return 2*sol.t_events[0][0], 2*sol.y_events[0][0][4]
def analyse(alpha, pq, bracket, brute=False):
    p_, q_ = pq; target = 2*np.pi*p_/q_
    v0 = brentq(lambda v: apsidal(alpha, v)[1]-target, *bracket, xtol=1e-14)
    Tr, ang = apsidal(alpha, v0); T = q_*Tr
    f = rhs(alpha)
    # move to a generic base point t0 (not an apsis)
    t0 = 0.37*Tr
    y0 = solve_ivp(f, [0, t0], [1, 0, 0, v0], method='DOP853', rtol=1e-13, atol=1e-14).y[:, -1]
    sol = solve_ivp(f, [0, T], np.concatenate([y0, np.eye(4).ravel()]), method='DOP853', rtol=1e-12, atol=1e-13, dense_output=True)
    yT = sol.y[:, -1]; clo = np.abs(yT[:4]-y0).max(); M = yT[4:].reshape(4, 4)
    ts = np.linspace(0, T, 200001)[1:]; Ys = sol.sol(ts)[4:].reshape(4, 4, -1)
    dB = Ys[0, 2]*Ys[1, 3]-Ys[0, 3]*Ys[1, 2]                   # det of B(t) = dq(t)/dp(t0)
    nconj = int(np.sum(dB[:-1]*dB[1:] < 0)); 
    A, B, C, D = M[:2, :2], M[:2, 2:], M[2:, :2], M[2:, 2:]
    Sm = C+(D-np.eye(2))@np.linalg.solve(B, np.eye(2)-A)
    # K = span(X_H, X_J) at the base point
    q = y0[:2]; p = y0[2:]; r = np.sqrt(q@q)
    XH = np.concatenate([p, -alpha*q/r**(alpha+2)]); XJ = np.concatenate([J2@q, J2@p])
    resK = max(np.abs((M-np.eye(4))@XH).max(), np.abs((M-np.eye(4))@XJ).max())
    Kb = np.linalg.qr(np.stack([XH, XJ], 1))[0]
    Cb = np.linalg.svd(np.eye(4)-Kb@Kb.T)[0][:, :2]           # a complement
    Om = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]])
    beta = ((M-np.eye(4))@Cb).T@Om@Cb
    wb = np.linalg.eigvalsh((beta+beta.T)/2); negb = int(np.sum(wb < 0)); asym = np.abs(beta-beta.T).max()/np.abs(beta).max()
    ind = nconj + 0
    line = 'alpha=%.2f  p/q=%d/%d  v0=%.12f  T=%.6f  closure %.1e  |(M-1)K| %.1e  |S| %.1e (must be 0)  #conj=%d  eig(b)=(%+.4g,%+.4g) asym %.0e  neg b=%d   ind+neg b = %d   nu=2q = %d   %s' % (
        alpha, p_, q_, v0, T, clo, resK, np.abs(Sm).max(), nconj, wb[0], wb[1], asym, negb, ind+negb, 2*q_, 'OK' if ind+negb == 2*q_ else 'FAIL')
    if brute:
        import scipy.sparse as sp, scipy.sparse.linalg as spl
        s0 = solve_ivp(f, [0, t0+T], [1, 0, 0, v0], method='DOP853', rtol=1e-13, atol=1e-14, dense_output=True)
        for N in (3000, 6000, 12000)[:(3 if T < 25 else 0)]:
            h = T/N; tt = t0 + np.arange(N)*h; Q = s0.sol(tt)[:2].T
            rr = np.sqrt((Q*Q).sum(1))
            Hq = alpha*(np.eye(2)[None]/rr[:, None, None]**(alpha+2) - (alpha+2)*Q[:, :, None]*Q[:, None, :]/rr[:, None, None]**(alpha+4))
            rows = []; cols = []; vals = []
            for a_ in range(2):
                for b_ in range(2):
                    rows.append(2*np.arange(N)+a_); cols.append(2*np.arange(N)+b_); vals.append((2.0/h if a_ == b_ else 0.0) - h*Hq[:, a_, b_])
                rows.append(2*np.arange(N)+a_); cols.append(2*((np.arange(N)+1) % N)+a_); vals.append(-np.ones(N)/h)
                rows.append(2*np.arange(N)+a_); cols.append(2*((np.arange(N)-1) % N)+a_); vals.append(-np.ones(N)/h)
            Hs = sp.csc_matrix((np.concatenate(vals)/h, (np.concatenate(rows), np.concatenate(cols))), shape=(2*N, 2*N))
            w = np.sort(spl.eigsh(Hs, k=ind+5, sigma=-3.0, which='LM', return_eigenvectors=False))
            line += '\n      brute-force Hessian N=%5d: %d eigenvalues < -1e-2;  the next five: %s' % (N, int(np.sum(w < -1e-2)), np.array2string(w[w >= -1e-2][:5] if np.sum(w >= -1e-2) else w[-5:], precision=5))
            line += '   lowest: %s' % np.array2string(w[:ind+1], precision=3)
    print(line, flush=True)
if __name__ == '__main__':
    # alpha = 0.5: apsidal angle/2pi between 2/3 (radial) and 0.8165 (circular); alpha = 1.5: between 1.414 (circular) and 2 (radial)
    vc = lambda a: np.sqrt(a)        # circular speed at r=1:  v^2 = alpha
    analyse(0.5, (4, 5), (0.01, vc(0.5)*0.999), brute=True)
    analyse(0.5, (3, 4), (0.01, vc(0.5)*0.999), brute=True)
    analyse(0.5, (7, 9), (0.01, vc(0.5)*0.999))
    analyse(0.5, (5, 7), (0.01, vc(0.5)*0.999))
    analyse(0.5, (13, 16), (0.01, vc(0.5)*0.999))
    analyse(1.5, (3, 2), (0.08, vc(1.5)*0.999), brute=True)
    analyse(1.5, (5, 3), (0.08, vc(1.5)*0.999))
    analyse(1.5, (7, 4), (0.08, vc(1.5)*0.999))
    analyse(1.5, (10, 7), (0.08, vc(1.5)*0.999))
    analyse(0.2, (2, 3), (0.01, vc(0.2)*0.999))
    analyse(0.2, (5, 7), (0.01, vc(0.2)*0.999))
    analyse(1.8, (3, 1), (0.3, vc(1.8)*0.999))
    analyse(1.8, (7, 2), (0.3, vc(1.8)*0.999))
    analyse(1.8, (5, 2), (0.3, vc(1.8)*0.999))
