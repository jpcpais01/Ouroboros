"""CRAFTSMAN T027: along the planar rotating families of craftsman_T027_thetafold_<key>.json:
  H*   = (2|E|^(1/2)/(3 tau)) det beta / mu^2   (INTUITIONIST's canonical Hill determinant, T024 §1; beta(u,v) = omega((Mhat-1)u, v) on V/S),
  Delta = (2-a)(2-b),  the tangent law  Delta dtheta = -H* dL*  (finite differences along the family),
  ind  = Morse index on loops twisted by R_theta, by the index theorem: (conjugate instants of t0 = zeros of det dq(t)/dv(t0), the same in
         the rotating frame) + neg(S), S from the blocks of Mhat = R_{-theta} M.   [parity of this number is algebra on Mhat: SKEPTIC T026]
Monodromy from the regularised integrator (craftsman_T013_var / T018_traj)."""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T018_morse as MO
m = np.ones(3)
def relP(m):
    P = np.zeros((6, 4)); P[0:2, 0:2] = np.eye(2); P[2:4, 0:2] = -np.eye(2)*m[0]/m[1]; P[0:2, 2:4] = np.eye(2); P[4:6, 2:4] = -np.eye(2)*m[0]/m[2]; return P
def hill(x0, tau, theta, M):
    Mh12 = L3.Rbig(-theta)@M; P = relP(m); P8 = np.block([[P, np.zeros((6, 4))], [np.zeros((6, 4)), P]])
    Mh = np.linalg.lstsq(P8, Mh12@P8, rcond=None)[0]; Kd = P.T@np.diag(np.repeat(m, 2))@P
    Om = np.block([[np.zeros((4, 4)), Kd], [-Kd, np.zeros((4, 4))]]); A = Mh-np.eye(8)
    U, sv, Vt = np.linalg.svd(A); Ec = Vt[:6].T; beta = (A@Ec).T@Om@Ec; db = np.linalg.det(beta)
    XH = L3.field(x0, m); XJ = L3.JB@x0; XV = np.linalg.lstsq(P8, np.column_stack([XH, XJ]), rcond=None)[0]
    F = np.column_stack([XV, Ec]); mu2 = np.linalg.det(F.T@Om@F); E = L3.energy(x0, m)
    return (2*abs(E)**0.5/(3*tau))*db/mu2, sv[5], sv[6]
def twisted_index(x0, tau, theta, h=0.005, nb=3):
    out = []
    for k in range(nb):
        xb = x0 if k == 0 else L3.flowvar(x0, m, tau*k/nb*0.61803, h)[0]
        t, B, xe, M = MO.flowtraj(xb, m, tau, h); P = MO.relbasis(m)
        d = np.linalg.det(np.einsum('ia,nij,jb->nab', P, B, P)); sg = np.sign(d); nconj = int(np.sum(sg[1:]*sg[:-1] < 0))
        Mh = L3.Rbig(-theta)@M; A_, B_, C_, D_ = Mh[:6, :6], Mh[:6, 6:], Mh[6:, :6], Mh[6:, 6:]
        Qm = np.diag(np.repeat(m, 2))@(C_+(D_-np.eye(6))@np.linalg.solve(B_, np.eye(6)-A_)); Qr = P.T@(0.5*(Qm+Qm.T))@P
        z1 = P.T@xb[6:]; z2 = P.T@(L3.JB[:6, :6]@xb[:6]); Zq, _ = np.linalg.qr(np.stack([z1, z2], 1))
        W = np.linalg.svd(np.eye(4)-Zq@Zq.T)[0][:, :2]; q = np.linalg.eigvalsh(W.T@Qr@W)
        out.append((nconj, int(np.sum(q < 0)), q))
    return out
for key in sys.argv[1].split(','):
    R = json.load(open(os.path.join(here, f'craftsman_T027_thetafold_{key}.json'))); n = len(R)
    rows = []
    for r in R:
        x = np.array(r['x']); xe, M, V, quad, info = L3.flowvar(x, m, r['T'], 0.005)
        Hs, s6, s7 = hill(x, r['T'], r['theta'], M); rows.append((r['theta'], r['Ls'], r['Ts'], r['a'][0], r['b'][0], (2-r['a'][0])*(2-r['b'][0]), Hs, s6, s7))
    A = np.array(rows); th, Ls, D, Hs = A[:, 0], A[:, 1], A[:, 5], A[:, 6]
    print(f"\n{key}: {n} orbits.  columns: idx theta L* T* a b Delta H* | tangent law ratio Delta*dtheta / (-H* dL*) (central differences) | twisted index (conj+negS at 3 base points)")
    dth = np.diff(th); dL = np.diff(Ls)
    kf = [k for k in range(1, n-1) if dth[k]*dth[k-1] < 0]; kL = [k for k in range(1, n-1) if dL[k]*dL[k-1] < 0]
    show = sorted(set([0, 1, n-2, n-1]+[j for k0 in kf+kL for j in range(max(0, k0-3), min(n, k0+4))]))
    for k in show:
        rat = D[k]*(th[k+1]-th[k-1])/(-Hs[k]*(Ls[k+1]-Ls[k-1])) if 0 < k < n-1 else np.nan
        ti = twisted_index(np.array(R[k]['x']), R[k]['T'], R[k]['theta'])
        tag = ' <- theta-fold' if k in kf else (' <- L*-fold' if k in kL else '')
        print('  %3d th=%+.6f L*=%.6f T*=%.6f a=%+.5f b=%+.5f Delta=%+.5f H*=%+.5e | %7.4f | ind=%s %s%s' % (
            k, th[k], Ls[k], A[k, 2], A[k, 3], A[k, 4], D[k], Hs[k], rat, sorted({c+q for c, q, _ in ti}), [(c, q) for c, q, _ in ti], tag), flush=True)
    sH = np.sign(Hs); print('  sign changes of H* at idx', [k for k in range(1, n) if sH[k] != sH[k-1]], ' theta-folds at', kf, ' sign changes of Delta at idx', [k for k in range(1, n) if np.sign(D[k]) != np.sign(D[k-1])], ' L*-folds at', kL)
