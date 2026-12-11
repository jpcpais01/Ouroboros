"""INTUITIONIST T022.  Direct sign of the Hill form at theta != 0.

For a relative periodic orbit Phi_tau z = R_theta z of the planar three-body problem (centre of mass removed, phase space V
of dimension 8 with omega = sum m_i dq_i ^ dv_i) put  Mhat = R_{-theta} DPhi_tau,  K = ker(Mhat - 1)  (= span(X_H, X_J) if the
orbit is non-degenerate) and  beta(u, v) = omega((Mhat - 1) u, v)  on V/K.  The sign of det beta does not depend on any basis.
Theorem P of the turn:  sign det beta = (-1)^ind,  ind = Morse index on loops twisted by R_theta (intuitionist_T022_twisted_index.py).
Law K (i):               sign det beta = - sign det(1 - P_red) * sign(dtheta/dL*).
Mhat comes from the variational equations integrated with the orbit (DOP853, rtol 1e-12); no finite differences.
"""
import numpy as np, json, os, sys
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)

def acc_and_jac(x, m):
    a = np.zeros((3, 2)); Jx = np.zeros((6, 6))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = x[j]-x[i]; r2 = d@d; r = np.sqrt(r2)
                a[i] += m[j]*d/r**3
                G = m[j]*(np.eye(2)/r**3 - 3*np.outer(d, d)/r**5)      # d a_i / d x_j ; d a_i / d x_i = -G
                Jx[2*i:2*i+2, 2*j:2*j+2] += G; Jx[2*i:2*i+2, 2*i:2*i+2] -= G
    return a, Jx

def rhs(t, y, m):
    x = y[:6].reshape(3, 2); v = y[6:12]; Y = y[12:].reshape(12, 12)
    a, Jx = acc_and_jac(x, m)
    A = np.zeros((12, 12)); A[:6, 6:] = np.eye(6); A[6:, :6] = Jx
    return np.concatenate([v, a.ravel(), (A@Y).ravel()])

def relbasis(m):
    P = np.zeros((6, 4))
    P[0:2, 0:2] = np.eye(2); P[2:4, 0:2] = -np.eye(2)*m[0]/m[1]
    P[0:2, 2:4] = np.eye(2); P[4:6, 2:4] = -np.eye(2)*m[0]/m[2]
    return P

def analyse(x0, tau, theta, m):
    y0 = np.concatenate([x0, np.eye(12).ravel()])
    s = solve_ivp(rhs, (0, tau), y0, args=(m,), rtol=1e-12, atol=1e-13, method='DOP853')
    ye = s.y[:, -1]; D = ye[12:].reshape(12, 12)
    c, sn = np.cos(theta), np.sin(theta); R = np.array([[c, -sn], [sn, c]]); R12 = np.kron(np.eye(6), R)
    clos = np.abs(ye[:12]-R12@x0).max()
    Mh12 = R12.T@D
    P = relbasis(m); P8 = np.block([[P, np.zeros((6, 4))], [np.zeros((6, 4)), P]])       # V = {(P a, P b)}
    Mh = np.linalg.lstsq(P8, Mh12@P8, rcond=None)[0]                                       # Mhat in V coordinates
    inv = np.abs(P8@Mh - Mh12@P8).max()
    Kd = P.T@np.diag(np.repeat(m, 2))@P
    Om = np.block([[np.zeros((4, 4)), Kd], [-Kd, np.zeros((4, 4))]])                       # omega(u, v) = u^T Om v
    sympl = np.abs(Mh.T@Om@Mh-Om).max()
    A = Mh-np.eye(8)
    U, sv, Vt = np.linalg.svd(A)
    Ecomp = Vt[:6].T                                                                       # complement of K = span of the two smallest
    beta = (A@Ecomp).T@Om@Ecomp                                                            # beta_ij = omega(A e_i, e_j)
    db = np.linalg.det(beta)
    # are X_H and X_J in the numerical kernel?
    x = x0[:6].reshape(3, 2); v = x0[6:]
    a, _ = acc_and_jac(x, m)
    J2 = np.array([[0., -1.], [1., 0.]]); J6 = np.kron(np.eye(3), J2)
    XH = np.concatenate([v, a.ravel()]); XJ = np.concatenate([J6@x0[:6], J6@v])
    kerr = max(np.abs(Mh12@XH-XH).max(), np.abs(Mh12@XJ-XJ).max())
    lam = np.linalg.eigvals(Mh); lam = lam[np.argsort(np.abs(lam-1))][4:]                 # drop the four multipliers 1
    Delta = np.prod(1-lam).real
    # canonical normalisation:  H = det[beta(e_i,e_j)] / mu(e)^2,  mu(e) = (omega^4/4!)(X_H, X_J, e_1..e_6),
    # mu(e)^2 = det of the Gram matrix of omega on (X_H, X_J, e).   H* = (2E^2/(3T*)) H = (2|E|^(1/2)/(3 tau)) H.
    XV = np.linalg.lstsq(P8, np.column_stack([XH, XJ]), rcond=None)[0]
    F = np.column_stack([XV, Ecomp]); mu2 = np.linalg.det(F.T@Om@F)
    vv = v.reshape(3, 2); K = 0.5*np.sum(m*np.sum(vv*vv, axis=1))
    Uu = sum(m[i]*m[j]/np.linalg.norm(x[i]-x[j]) for i in range(3) for j in range(i+1, 3)); En = K-Uu
    Hstar = (2*abs(En)**0.5/(3*tau))*db/mu2
    return dict(clos=clos, inv=inv, sympl=sympl, sv=sv, detbeta=db, kerr=kerr, Delta=Delta, Hstar=Hstar)

if __name__ == "__main__":
    print("columns: theta | closure | sympl. defect | sing. values 6,7,8 of Mhat-1 | det beta on V/K | Delta=det(1-P_red) | sign(dtheta/dL*) | -sign(Delta)sign(dtheta/dL*) || H* = (2E^2/3T*) det beta / mu^2 against Law K (i)")
    print("(A) Henon's rotating eights")
    fam = json.load(open(os.path.join(here, 'craftsman_T013_roteight.json'))); m = np.ones(3)
    indA = {0.0: 2, 0.4: 2, 0.856: 2, 1.5: 2, 1.971: 2, 2.5: 2, 3.08: 2, 3.814: 2}
    for tg in [0.0, 0.4, 0.856, 1.5, 1.971, 2.5, 3.08, 3.814, 4.5, 4.9]:
        k = min(range(len(fam)), key=lambda i: abs(fam[i]['theta']-tg)); o = fam[k]
        x0 = np.array(o['x']); best = None
        for sgn in (+1, -1):
            r = analyse(x0, o['T'], sgn*o['theta'], m)
            if best is None or r['clos'] < best[0]['clos']: best = (r, sgn)
        r, sgn = best
        k2 = min(k+1, len(fam)-1); k1 = max(k-1, 0)
        sk = np.sign((fam[k2]['theta']-fam[k1]['theta'])*(fam[k2]['Ls']-fam[k1]['Ls']))
        ths = np.array([f['theta'] for f in fam]); Lss = np.array([f['Ls'] for f in fam])
        chi = -14.364051 if k == 0 else CubicSpline(Lss[::-1], ths[::-1])(o['Ls'], 1)       # dtheta/dL* (L* is monotone on this family)
        print(f"  {o['theta']:.4f} | {r['clos']:.0e} | {r['sympl']:.0e} | {r['sv'][5]:.2e} {r['sv'][6]:.1e} {r['sv'][7]:.1e} | {r['detbeta']:+.4e} | {r['Delta']:+.5f} (cat. {(2-o['a'][0])*(2-o['b'][0]):+.5f}) | {sk:+.0f} | {-np.sign(r['Delta'])*sk:+.0f} || H*={r['Hstar']:+.6f}  -Delta*dtheta/dL*={-r['Delta']*chi:+.6f}  ratio={r['Hstar']/(-r['Delta']*chi):.6f}", flush=True)
    print("(B) hierarchical family, masses (0.3, 1, 2)")
    from skeptic_T011_hier_lib import data
    m = np.array([0.3, 1.0, 2.0]); zs = np.load(os.path.join(here, 'skeptic_T011_fold_z.npy'))
    idxs = (30, 60, 78, 84, 90, 102, 126, 162); ds = {i: data(zs[i][0], zs[i][1:], m) for i in range(len(zs)) if i in idxs or i-1 in idxs or i+1 in idxs}
    for i in idxs:
        d = ds[i]; r = analyse(d['y0'][:12], d['T'], d['theta'], m)
        sk = np.sign((ds[i+1]['theta']-ds[i-1]['theta'])*(ds[i+1]['Ls']-ds[i-1]['Ls']))
        dth = (ds[i+1]['theta']-ds[i-1]['theta']); dLs = (ds[i+1]['Ls']-ds[i-1]['Ls'])     # differential form: Delta dtheta = -H* dL*
        print(f"  idx {i} {d['theta']:.5f} | {r['clos']:.0e} | {r['sympl']:.0e} | {r['sv'][5]:.2e} {r['sv'][6]:.1e} {r['sv'][7]:.1e} | {r['detbeta']:+.4e} | {r['Delta']:+.5f} | {sk:+.0f} | {-np.sign(r['Delta'])*sk:+.0f}   L*={d['Ls']:.7f} || H*={r['Hstar']:+.5f}  Delta*dtheta={r['Delta']*dth:+.4e}  -H* dL*={-r['Hstar']*dLs:+.4e}  ratio={r['Delta']*dth/(-r['Hstar']*dLs):.4f}", flush=True)
