r"""INTUITIONIST T027.  Morse index in SPACE of the three families born from a planar L = 0 orbit (twisted loops
q(t+tau) = R q(t), R = rotation by theta about the orbit's own angular momentum; fixed tau and R; centre of mass removed;
no symmetry imposed).

Method: Morse's broken-extremal reduction (exact, no grid error).  Cut [0,tau] at nodes t_0 < ... < t_K = t_0 + tau, closer
together than the first conjugate time.  On piecewise Jacobi fields with free node values xi_k (xi_K = R xi_0) the second
variation is
    Q = sum_k  xi_{k+1}.D_k B_k^{-1} xi_{k+1} - 2 xi_k.B_k^{-1} xi_{k+1} + xi_k.B_k^{-1}A_k xi_k ,
(A_k,B_k,C_k,D_k) = blocks of the transfer matrix of segment k in (xi, v).  ind Q = Morse index, null Q = dim ker(Mhat-1).
Zero modes are zero to integration accuracy; they do not scale with a grid.

Predictions tested (turn T027, section 3):  with k_i = 1/b_i,
    ind_3D(Gamma_i) = ind_planar(gamma_0) + nu - neg(B) + #{ j != i : k_j < k_i } .
  eight (ind_pl 2, nu 6, neg B 1; k = long -0.224, normal -0.061, short +0.604):   eight 7 (nullity 4);
        P12 (long) 7;  Henon's planar family 8;  Gamma_2 (short) 9.
  I.B_1 (ind_pl 9, nu 16, neg B 2; k = -0.474 (b*=-2.11), -0.248 (b*=-4.03), normal +0.0845):  I.B_1 23 (nullity 4);
        'hi' (b*=-2.11) 23;  'lo' (b*=-4.03) 24;  planar family 25.
"""
import numpy as np, json, os, sys, csv
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T018_spatial as S
m = np.ones(3)
Pc = np.linalg.svd(np.kron(np.ones((1, 3)), np.eye(3)))[2][3:].T          # 9 x 6 orthonormal basis of {sum xi_i = 0} (equal masses)

def nodes_for(z, tau, c=0.35):
    """nodes with  dt * sqrt(4/rmin^3) <= c  (well below the first conjugate time of a segment)"""
    ts = np.linspace(0, tau, 20001)
    s = solve_ivp(lambda t, y: S.field(y, m), (0, tau), z, method='DOP853', rtol=1e-11, atol=1e-13, t_eval=ts)
    q = s.y[:9].T.reshape(-1, 3, 3)
    rmin = np.min([np.linalg.norm(q[:, i]-q[:, j], axis=1) for i, j in S.PAIRS], axis=0)
    w = np.sqrt(4/rmin**3); cum = np.concatenate([[0], np.cumsum(0.5*(w[1:]+w[:-1])*np.diff(ts))])
    K = int(np.ceil(cum[-1]/c)); nodes = np.interp(np.linspace(0, cum[-1], K+1), cum, ts); nodes[0] = 0; nodes[-1] = tau
    return nodes, rmin.min()

def index3d(z, tau, n, theta, rtol=1e-11):
    nodes, rmin = nodes_for(z, tau); K = len(nodes)-1
    y0 = np.concatenate([z, np.eye(18).ravel()])
    s = solve_ivp(S.rhs_var, (0, tau), y0, args=(m,), method='DOP853', rtol=rtol, atol=rtol*1e-2, t_eval=nodes)
    Phi = [s.y[18:, k].reshape(18, 18) for k in range(K+1)]
    R = S.rot3(n, theta); R9 = np.kron(np.eye(3), R); rho = Pc.T@R9@Pc
    clos = np.abs(np.kron(np.eye(6), R)@z-s.y[:18, -1]).max()
    Q = np.zeros((6*K, 6*K)); W = np.zeros(6*K)
    for k in range(K):
        T = Phi[k+1]@np.linalg.inv(Phi[k])
        A = Pc.T@T[:9, :9]@Pc; B = Pc.T@T[:9, 9:]@Pc; D = Pc.T@T[9:, 9:]@Pc
        Bi = np.linalg.inv(B); DBi = D@Bi; BiA = Bi@A
        E = np.eye(6) if k+1 < K else rho                                   # xi_{k+1} = E eta_{(k+1) mod K}
        a = slice(6*k, 6*k+6); k1 = (k+1) % K; b = slice(6*k1, 6*k1+6)
        Q[b, b] += E.T@(0.5*(DBi+DBi.T))@E; Q[a, a] += 0.5*(BiA+BiA.T)
        Q[a, b] -= Bi@E; Q[b, a] -= (Bi@E).T
        W[a] += 0.5*(nodes[k+1]-nodes[k]); W[b] += 0.5*(nodes[k+1]-nodes[k])
    ev = eigh(Q, np.diag(W), eigvals_only=True)
    return ev, clos, K, rmin

def report(tag, z, tau, n, theta, pred):
    ev, clos, K, rmin = index3d(z, tau, n, theta)
    small = np.sort(np.abs(ev))[:8]; null = int(np.sum(np.abs(ev) < 1e-6)); neg = int(np.sum(ev < -1e-6))
    near = ev[np.argsort(np.abs(ev))[:6]]
    print(f"{tag:34s} theta={theta:+.4f} K={K:4d} rmin={rmin:.3f} closure={clos:.1e}  INDEX={neg:3d} nullity={null}  predicted {pred}  "
          f"{'OK' if neg == pred else 'MISMATCH'}   six eigenvalues nearest 0: {np.array2string(np.sort(near), precision=3)}", flush=True)
    return neg

def fam_rows(name): return [json.loads(l) for l in open(os.path.join(here, name))]
def axis_of(r):
    z = np.array(r['z']); J = S.angmom(z, m); return np.sign(r['Ls'])*J/np.linalg.norm(J)

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "eight"
    ez = np.array([0., 0, 1])
    if which == "eight":
        z0, T0 = S.eight(); E0 = S.energy(z0, m); z0, T0, r0, M0 = S.newton(z0, T0, ez, 0.0, m, E0)
        report("eight", z0, T0, ez, 0.0, 7)
        fam = json.load(open(os.path.join(here, 'craftsman_T013_roteight.json')))
        for k in (5, 8, 12, 18):
            o = fam[k]; x = np.array(o['x']); z = np.zeros(18)
            for i in range(3): z[3*i:3*i+2] = x[2*i:2*i+2]; z[9+3*i:9+3*i+2] = x[6+2*i:8+2*i]
            th = o['theta']; ok = None
            for sg in (1, -1):                                              # sign convention of the stored theta
                zz = solve_ivp(lambda t, y: S.field(y, m), (0, o['T']), z, method='DOP853', rtol=1e-11, atol=1e-13).y[:, -1]
                if np.abs(np.kron(np.eye(6), S.rot3(ez, sg*th))@z-zz).max() < 1e-6: ok = sg
            report("Henon planar family (normal axis)", z, o['T'], ez, ok*th, 8)
        for name, tag, pred in (('craftsman_T018_spatial_long.jsonl', 'P12 (long axis, b*=-3.93)', 7),
                                ('craftsman_T018_spatial_short.jsonl', 'Gamma_2 (short axis, b*=+1.46)', 9)):
            rows = fam_rows(name)
            for tg in (0.07, 0.2, 0.42, 0.8):
                r = min(rows, key=lambda r: abs(r['theta']-tg))
                report(tag, np.array(r['z']), r['tau'], axis_of(r), r['theta'], pred)
    if which == "IB1":
        row = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2017_equal_mass.csv')))}['I.B_1']
        vx, vy = float(row['v1']), float(row['v2'])
        z0 = np.array([-1, 0, 0, 1, 0, 0, 0, 0, 0, vx, vy, 0, vx, vy, 0, -2*vx, -2*vy, 0], float); T0 = float(row['T']); E0 = S.energy(z0, m)
        z0, T0, r0, M0 = S.newton(z0, T0, ez, 0.0, m, E0)
        report("I.B_1", z0, T0, ez, 0.0, 23)
        for name, tag, pred in (('craftsman_T018_spatial_I.B_1_hi.jsonl', "I.B_1 'hi' (b*=-2.11, middle)", 23),
                                ('craftsman_T018_spatial_I.B_1_lo.jsonl', "I.B_1 'lo' (b*=-4.03)", 24)):
            rows = fam_rows(name)
            for tg in (0.06, 0.12, 0.2):
                r = min(rows, key=lambda r: abs(r['theta']-tg))
                report(tag, np.array(r['z']), r['tau'], axis_of(r), r['theta'], pred)
