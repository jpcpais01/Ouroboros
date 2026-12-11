r"""SKEPTIC T022: Proposition S (SCHOLAR T018 par. 5), integer form, tested where the reduced system is NOT empty and Condition A' holds.
System: one body in the plane, H = |p|^2/2 + U(r,t),  U = a r^pw/pw + (eps/2) cos(2 pi t/T) r^2   (T-periodic forcing: no energy
integral, so the only symmetry field is the rotation Jq; k = 1, n = 2).  T-periodic orbits with L != 0 (Jq never vanishes: nu = 0).
Reduced (Routh) system: one degree of freedom, r'' = L^2/r^3 - U_r(r,t).
   ind      = Morse index of the planar T-periodic orbit      = #conj(4x4 flow) + neg S on the complement of ker S
   ind_red  = Morse index of the reduced T-periodic orbit     = #conj(2x2 flow) + [S_red < 0]
   b        = omega((M-1)u, u), u in ker(M-1)^2 \ ker(M-1)    (same omega and sign convention as in skeptic_T022_S1_rosette.py)
Proposition S:  ind_red = ind + [b < 0]."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
Om = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]])
def make(a, pw, eps, T):
    w = 2*np.pi/T
    Ur = lambda r, t: a*r**(pw-1) + eps*np.cos(w*t)*r
    Urr = lambda r, t: a*(pw-1)*r**(pw-2) + eps*np.cos(w*t)
    def f(t, y):
        q = y[:2]; r = np.hypot(*q); ur = Ur(r, t); out = np.empty_like(y); out[:2] = y[2:4]; out[2:4] = -ur/r*q
        if len(y) > 4:
            Y = y[4:].reshape(4, 4); Hq = ur/r*np.eye(2) + (Urr(r, t)-ur/r)*np.outer(q, q)/r**2
            out[4:] = (np.block([[np.zeros((2, 2)), np.eye(2)], [-Hq, np.zeros((2, 2))]])@Y).ravel()
        return out
    def fr(L):
        def g(t, y):
            r, pr = y[0], y[1]; out = np.empty_like(y); out[0] = pr; out[1] = L*L/r**3 - Ur(r, t)
            if len(y) > 2:
                Y = y[2:].reshape(2, 2); out[2:] = (np.array([[0, 1], [-(3*L*L/r**4 + Urr(r, t)), 0]])@Y).ravel()
            return out
        return g
    return f, fr
def run(a, pw, eps, T, m, tag=''):
    f, fr = make(a, pw, eps, T); wc = 2*np.pi*m/T; rc = (wc*wc/a)**(1.0/(pw-2)); L0 = rc*rc*wc
    def F(u):
        r0, pr0, L = u
        y = solve_ivp(f, [0, T], [r0, 0, pr0, L/r0], method='DOP853', rtol=1e-12, atol=1e-13).y[:, -1]
        return [y[0]-r0, y[1], y[2]-pr0]
    u, info, ier, msg = fsolve(F, [rc, 0.0, L0], xtol=1e-13, full_output=True)
    r0, pr0, L = u; res = np.abs(F(u)).max()
    if res > 1e-9:
        print('%s a=%g pw=%g eps=%g T=%g m=%d: Newton did not converge (closure %.0e): EXCLUDED' % (tag, a, pw, eps, T, m, res)); return None
    y0 = np.array([r0, 0, pr0, L/r0])
    sol = solve_ivp(f, [0, T], np.concatenate([y0, np.eye(4).ravel()]), method='DOP853', rtol=1e-12, atol=1e-13, dense_output=True)
    ts = np.linspace(0, T, 400001)[1:]; Z = sol.sol(ts); Ys = Z[4:].reshape(4, 4, -1)
    rr = np.hypot(Z[0], Z[1]); ecc = (rr.max()-rr.min())/(rr.max()+rr.min())
    turns = np.unwrap(np.arctan2(Z[1], Z[0]))[-1]/(2*np.pi)
    dB = Ys[0, 2]*Ys[1, 3]-Ys[0, 3]*Ys[1, 2]; nconj = int(np.sum(dB[:-1]*dB[1:] < 0))
    M = Ys[:, :, -1]; A, B, C, D = M[:2, :2], M[:2, 2:], M[2:, :2], M[2:, 2:]
    S = C+(D-np.eye(2))@np.linalg.solve(B, np.eye(2)-A); wS = np.linalg.eigvalsh((S+S.T)/2); iz = np.argmin(np.abs(wS))
    negS = int(wS[1-iz] < 0); ind = nconj+negS
    XJ = np.array([-y0[1], y0[0], -y0[3], y0[2]]); XJ /= np.linalg.norm(XJ)
    N1 = M-np.eye(4); sv = np.linalg.svd(N1@N1, compute_uv=False); Vt = np.linalg.svd(N1@N1)[2]
    Ng = Vt[2:].T                                        # generalised eigenspace (dim 2 if non-degenerate mod the symmetry)
    uu = Ng@np.linalg.svd((np.eye(4)-np.outer(XJ, XJ))@Ng)[2][0]; uu -= (uu@XJ)*XJ
    b = (N1@uu)@Om@uu; par = np.linalg.norm(N1@uu-((N1@uu)@XJ)*XJ)/np.linalg.norm(N1@uu)
    # reduced system
    solr = solve_ivp(fr(L), [0, T], [r0, pr0, 1, 0, 0, 1], method='DOP853', rtol=1e-12, atol=1e-13, dense_output=True)
    Zr = solr.sol(ts); Br = Zr[3]; nconj_r = int(np.sum(Br[:-1]*Br[1:] < 0))
    Ar, Br_, Cr, Dr = Zr[2, -1], Zr[3, -1], Zr[4, -1], Zr[5, -1]; Sr = Cr+(Dr-1)*(1-Ar)/Br_
    ind_red = nconj_r+int(Sr < 0); tr = Ar+Dr
    ok = (ind_red == ind+int(b < 0))
    print('%s a=%g pw=%g eps=%g T=%g m=%d: L=%.6f closure %.0e, (rmax-rmin)/(rmax+rmin)=%.3f, turns %.6f | ind = %d+%d = %d | reduced: %d+%d = %d (tr P_red = %+.3f) | '
          'sv((M-1)^2) = %.1e %.1e | %.1e %.1e, (M-1)u along X_J to %.0e, b = %+.4g, kerS %.0e | ind_red - ind = %d, [b<0] = %d  %s' % (
          tag, a, pw, eps, T, m, L, res, ecc, turns, nconj, negS, ind, nconj_r, int(Sr < 0), ind_red, tr, sv[0], sv[1], sv[2], sv[3], par, b, abs(wS[iz]), ind_red-ind, int(b < 0), 'OK' if ok else 'FAIL'), flush=True)
    return ok
if __name__ == '__main__':
    n = 0; good = 0
    for (a, pw, eps, T, m) in [(1, 4, 0.5, 5.0, 1), (1, 4, 0.5, 5.0, 2), (1, 4, 0.8, 9.0, 1), (1, 4, 0.8, 9.0, 3), (1, 4, 1.5, 12.0, 2), (1, 6, 0.7, 7.0, 2),
                               (1, -1, 0.02, 5.0, 1), (1, -1.2, 0.03, 9.0, 2), (1, -0.8, 0.02, 12.0, 3), (1, 4, 2.5, 14.0, 3), (1, 0.5, 0.3, 14.0, 3), (1, -0.5, 0.1, 16.0, 3), (1, -0.5, 0.03, 7.0, 1), (1, -0.5, 0.05, 11.0, 2), (1, 1, 0.1, 6.0, 1),
                               (1, 1, 0.2, 10.0, 3), (1, 3, 0.6, 8.0, 2), (1, 0.5, 0.1, 9.0, 2), (1, -1.5, 0.02, 8.0, 1)]:
        ok = run(a, pw, eps, T, m)
        if ok is not None: n += 1; good += ok
    print('Proposition S (integer form) holds on %d of %d orbits' % (good, n))
