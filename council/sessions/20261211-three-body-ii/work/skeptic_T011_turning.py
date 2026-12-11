"""SKEPTIC T011: test of the turning-point corollary on a real fold.
On the family of skeptic_T011_hier_fold.py (masses 0.3,1,2) L* has a turning point.  The proven half of the
corollary (implicit function theorem + first law) says: there the reduced monodromy has an extra multiplier +1.
Monodromy M = R_{-theta} DPhi_T (12x12, variational equations integrated exactly).  After removing the centre
of mass (eigenvalues e^{+-i theta}, each double) the spectrum is {1,1,1,1} + {mu1,1/mu1} + {mu2,1/mu2};
with a = mu1+1/mu1, b = mu2+1/mu2 computed from traces (robust to the Jordan block at 1),
    Delta := (2-a)(2-b) = det(1 - P) of the reduced isoenergetic map.   Delta = 0 <=> extra multiplier +1.
"""
import numpy as np, sys
from scipy.integrate import solve_ivp
from skeptic_T011_hier_lib import state0, data, RT, AT

def rhs_var(t, y, m):
    x = y[:6].reshape(3, 2); v = y[6:12].reshape(3, 2); Phi = y[12:].reshape(12, 12)
    a = np.zeros((3, 2)); G = np.zeros((6, 6))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = x[j]-x[i]; r2 = d @ d; r = np.sqrt(r2)
                a[i] += m[j]*d/r**3
                B = m[j]*(np.eye(2)/r**3 - 3*np.outer(d, d)/r**5)
                G[2*i:2*i+2, 2*j:2*j+2] += B; G[2*i:2*i+2, 2*i:2*i+2] -= B
    A = np.zeros((12, 12)); A[:6, 6:] = np.eye(6); A[6:, :6] = G
    return np.concatenate([v.ravel(), a.ravel(), (A @ Phi).ravel()])

def Delta(z, m):
    d = data(z[0], z[1:], m)
    y0 = np.concatenate([d['y0'][:12], np.eye(12).ravel()])
    s = solve_ivp(rhs_var, (0, d['T']), y0, args=(m,), method='DOP853', rtol=RT, atol=AT)
    Phi = s.y[12:, -1].reshape(12, 12)
    c, s_ = np.cos(-d['theta']), np.sin(-d['theta']); R = np.array([[c, -s_], [s_, c]])
    Rb = np.kron(np.eye(6), R)
    M = Rb @ Phi
    symp = np.abs(np.linalg.det(M) - 1)
    t1 = np.trace(M) - 4*np.cos(d['theta']); t2 = np.trace(M @ M) - 4*np.cos(2*d['theta'])
    apb = t1 - 4; a2b2 = t2; ab = (apb**2 - a2b2)/2
    disc = apb**2 - 4*ab
    return 4 - 2*apb + ab, apb, ab, disc, d, symp

if __name__ == "__main__":
    m = np.array([0.3, 1.0, 2.0])
    zs = np.load('skeptic_T011_fold_z.npy')   # written by skeptic_T011_hier_fold.py
    rows = []
    for i in range(0, len(zs), 6):
        De, apb, ab, disc, d, symp = Delta(zs[i], m)
        rows.append((i, zs[i][0], d['theta'], d['Ls'], d['Ts'], De, apb, ab, disc))
    A = np.array(rows)
    print("  idx     D        theta       L*          T*          Delta=(2-a)(2-b)     a+b        ab      disc")
    for r in A:
        print(f"  {int(r[0]):3d}  {r[1]:.4f}  {r[2]:+.6f}  {r[3]:+.8f}  {r[4]:.6f}   {r[5]:+.6e}   {r[6]:+.4f}  {r[7]:+.4f}  {r[8]:+.2e}")
    dL = np.diff(A[:, 3]); k = np.where(dL[:-1]*dL[1:] < 0)[0]
    kz = np.where(A[:-1, 5]*A[1:, 5] < 0)[0]
    print("turning points of L* between rows:", [(int(A[j,0]), int(A[j+2,0])) for j in k])
    print("sign changes of Delta between rows:", [(int(A[j,0]), int(A[j+1,0])) for j in kz])
    # ---- refinement: locate the L* extremum and the zero of Delta along the curve (arclength s) ----
    from scipy.interpolate import CubicSpline
    from scipy.optimize import brentq
    idx = np.arange(70, 101)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(zs[idx], axis=0), axis=1))])
    vals = [Delta(zs[i], m) for i in idx]
    Ls = np.array([v[4]['Ls'] for v in vals]); De = np.array([v[0] for v in vals]); th = np.array([v[4]['theta'] for v in vals])
    cL, cD, cth = CubicSpline(s, Ls), CubicSpline(s, De), CubicSpline(s, th)
    sL = brentq(lambda x: cL(x, 1), s[3], s[-4]); sD = brentq(cD, s[3], s[-4])
    print(f"refined: L* extremum at s = {sL:.6f} (theta = {cth(sL):.7f}, L* = {cL(sL):.10f});  "
          f"Delta = 0 at s = {sD:.6f} (theta = {cth(sD):.7f});  step in s between samples = {s[1]-s[0]:.4f}")
    print(f"         Delta at the L* extremum = {cD(sL):+.2e}   (Delta ranges over [{De.min():+.2f},{De.max():+.2f}] on this window)")
