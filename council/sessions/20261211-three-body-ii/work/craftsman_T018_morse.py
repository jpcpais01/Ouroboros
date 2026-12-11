"""CRAFTSMAN T018: planar Morse index of a periodic three-body orbit (action int K+U on T-periodic loops, fixed period,
fixed rotation angle theta = 0), by the Morse index theorem for periodic problems:

      ind = #{conjugate instants of t0 in (t0, t0+T)}  +  neg(Q_t0),

  * conjugate instants: zeros of det B(t), B(t) = d q(t)/d v(t0) (6x6; the centre-of-mass block is t*1, never singular),
    counted by sign changes of det B on the integrator's own (collision-adapted) steps;
  * Q_t0(xi) = xi^T Mass [ C + (D-1) B^{-1} (1-A) ] xi : second variation on the Jacobi fields broken at t0 with
    zeta(t0) = zeta(t0+T) = xi   (M = [[A,B],[C,D]] the monodromy in (q,v)).  Q has 4 zero modes (2 centre of mass,
    time translation xi = v(t0), rotation xi = J q(t0)) and 2 non-trivial eigenvalues q1 <= q2.
  The index must not depend on t0: every orbit is done from NB base points.
Also: chi* = d theta / d L* from the monodromy alone ((M-1) Y = X_J, chi = 1/dJ(Y)), and a, b.
"""
import numpy as np, ctypes, os, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3
_so = os.path.join(here, 'craftsman_T018_traj.so')
_lib = ctypes.CDLL(_so); _dp = ctypes.POINTER(ctypes.c_double)
_lib.flowtraj.argtypes = [_dp, _dp, ctypes.c_double, ctypes.c_double, ctypes.c_long, _dp, _dp, _dp, _dp, _dp]
def _p(a): return a.ctypes.data_as(_dp)

def flowtraj(x, m, T, h=0.01):
    nmax = int(3e5 + 45.0*T/h)
    t = np.zeros(nmax); B = np.zeros(36*nmax); n = np.zeros(1); xe = np.zeros(12); M = np.zeros(144)
    _lib.flowtraj(_p(np.ascontiguousarray(x, float)), _p(np.ascontiguousarray(m, float)), h, T, nmax, _p(t), _p(B), _p(n), _p(xe), _p(M))
    n = int(n[0])
    if n < 0: raise RuntimeError('flowtraj: step limit')
    return t[:n].copy(), B[:36*n].reshape(n, 6, 6).copy(), xe, M.reshape(12, 12)

def relbasis(m):
    """orthonormal (Euclidean) basis of {sum m_i dq_i = 0} in R^6: 6x4."""
    c = np.zeros((2, 6)); c[0, 0::2] = m; c[1, 1::2] = m
    u, s, vt = np.linalg.svd(c); return vt[2:].T

def morse_from(x0, m, T, h=0.01):
    t, B, xe, M = flowtraj(x0, m, T, h)
    P = relbasis(m)
    mm = np.repeat(m, 2); Mass = np.diag(mm)
    # relative Dirichlet block: P^T Mass B P is the natural (covariant) form; its determinant has the zeros of det B_rel
    Br = np.einsum('ia,nij,jb->nab', P, B, P)          # B commutes with the splitting only in the mass metric; use projector form:
    # exact: B maps boosts u*(1,..) to t*u*(1,..) and relative dv to relative dq (momentum conservation), so P^T B P is the block.
    d = np.linalg.det(Br)
    sg = np.sign(d); nz = int(np.sum(sg[1:]*sg[:-1] < 0))
    # near-misses: local minima of |det| normalised, to flag possible double zeros
    sv = np.linalg.svd(Br, compute_uv=False)[:, -1]/np.maximum(1e-300, np.linalg.svd(Br, compute_uv=False)[:, 0])
    A_, B_, C_, D_ = M[:6, :6], M[:6, 6:], M[6:, :6], M[6:, 6:]
    Qm = Mass @ (C_ + (D_-np.eye(6)) @ np.linalg.solve(B_, np.eye(6)-A_))
    asym = np.abs(Qm-Qm.T).max()/np.abs(Qm).max()
    Qr = P.T @ (0.5*(Qm+Qm.T)) @ P
    ev = np.linalg.eigvalsh(Qr)
    # the two zero modes are known: project them out exactly
    z1 = P.T @ x0[6:]; z2 = P.T @ (L3.JB[:6, :6] @ x0[:6])
    Zq, _ = np.linalg.qr(np.stack([z1, z2], 1))
    W = np.linalg.svd(np.eye(4)-Zq@Zq.T)[0][:, :2]
    q12 = np.linalg.eigvalsh(W.T@Qr@W)
    zero_leak = np.abs(Qr@Zq).max()/np.abs(Qr).max()
    condB = np.linalg.cond(P.T@B_@P)
    return dict(nconj=nz, q=q12, negQ=int(np.sum(q12 < 0)), ind=nz+int(np.sum(q12 < 0)), asym=asym, zero_leak=zero_leak, condB=condB,
                evQ=ev, svmin=float(sv[5:].min()) if len(sv) > 5 else np.nan, nsteps=len(t), M=M, xe=xe)

def chi_star(x, m, M):
    """chi* = d theta/d L* at an L = 0 periodic orbit, from the monodromy alone."""
    XJ = L3.JB @ x
    Y = np.linalg.lstsq(M-np.eye(12), XJ, rcond=1e-9)[0]
    res = np.linalg.norm((M-np.eye(12))@Y-XJ)/np.linalg.norm(XJ)
    mm = np.repeat(m, 2)
    # dJ(Y): J = sum m (x vy - y vx)
    q = x[:6].reshape(3, 2); v = x[6:].reshape(3, 2); dq = Y[:6].reshape(3, 2); dv = Y[6:].reshape(3, 2)
    dJ = float(np.sum(m*(dq[:, 0]*v[:, 1]+q[:, 0]*dv[:, 1]-dq[:, 1]*v[:, 0]-q[:, 1]*dv[:, 0])))
    E = L3.energy(x, m)
    return (1.0/dJ)/np.sqrt(abs(E)), res        # equal total-mass normalisation: L* = L |E|^{1/2}

def morse(x, m, T, h=0.01, nb=3):
    """index from nb base points along the orbit; returns list of dicts."""
    out = []
    for k in range(nb):
        t0 = T*k/nb*0.61803
        x0 = x if k == 0 else L3.flowvar(x, m, t0, h)[0]
        out.append(morse_from(x0, m, T, h))
    return out

if __name__ == '__main__':
    m = np.ones(3)
    def ic(vx, vy): return np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float)
    x = ic(0.3471168881, 0.5327249454); T = 6.3259139829
    for h in (0.01, 0.005):
        R = morse(x, m, T, h, nb=4)
        for r in R: print('eight h=%g: nconj=%d q=%s negQ=%d ind=%d asym=%.1e leak=%.1e condB=%.1e svmin=%.1e steps=%d' % (h, r['nconj'], r['q'], r['negQ'], r['ind'], r['asym'], r['zero_leak'], r['condB'], r['svmin'], r['nsteps']))
    print('chi* eight', chi_star(x, m, R[0]['M']))
