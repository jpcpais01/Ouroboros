"""INTUITIONIST T022.  Law K (ii) at theta != 0, where P_red is 4x4.

Morse index of the action on TWISTED loops  xi(t+tau) = R_theta xi(t)  (fixed tau, fixed theta, centre of mass removed,
no symmetry imposed), by diagonalising the discretised second variation on a uniform grid.  Eigenvalues are divided by
h = tau/N: genuine eigenvalues converge, the two symmetry zero modes (time shift, rotation) go to 0 like h^2.

Law K (ii):  sign H = (-1)^ind,  hence  eps := sign det(1-P_red) = -(-1)^ind sign(dL*/dtheta).
 (A) Henon's rotating eights (states: craftsman_T013_roteight.json): eps = +1, kappa < 0 on the whole family, so ind must be
     even; and since neither det(1-P_red) nor dtheta, dL* vanishes on the family, ind must be CONSTANT (= 2, its value at theta=0).
 (B) the hierarchical family with masses (0.3,1,2) of skeptic_T011 (it has a turning point of L*, where eps flips):
     ind must be even on BOTH sides and must not change through the turning point.
"""
import numpy as np, json, os, sys
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)

def field(t, y, m):
    x = y[:6].reshape(3, 2); v = y[6:].reshape(3, 2); a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = x[j]-x[i]; a[i] += m[j]*d/(d@d)**1.5
    return np.concatenate([v.ravel(), a.ravel()])

def relbasis(m):
    """6x4 basis of {sum m_i xi_i = 0}"""
    P = np.zeros((6, 4))
    P[0:2, 0:2] = np.eye(2); P[2:4, 0:2] = -np.eye(2)*m[0]/m[1]
    P[0:2, 2:4] = np.eye(2); P[4:6, 2:4] = -np.eye(2)*m[0]/m[2]
    return P

def twisted_index(x0, tau, theta, m, N, nev=14):
    ts = np.linspace(0, tau, N, endpoint=False)
    sol = solve_ivp(field, (0, tau), x0, t_eval=ts, args=(m,), rtol=1e-12, atol=1e-13, method='DOP853')
    xe = solve_ivp(field, (0, tau), x0, args=(m,), rtol=1e-12, atol=1e-13, method='DOP853').y[:, -1]
    c, s = np.cos(theta), np.sin(theta); R = np.array([[c, -s], [s, c]]); R6 = np.kron(np.eye(3), R)
    clos = np.abs(xe[:6]-R6@x0[:6]).max()                      # q(tau) = R_theta q(0) ?
    Q = sol.y[:6].T; h = tau/N; P = relbasis(m); Mm = np.diag(np.repeat(m, 2))
    Kd = P.T@Mm@P; rho = np.linalg.solve(Kd, P.T@Mm@R6@P)      # R6 P = P rho
    n = 4*N; H = np.zeros((n, n))
    for k in range(N):
        k1 = (k+1) % N; s0 = slice(4*k, 4*k+4); s1 = slice(4*k1, 4*k1+4)
        B = np.eye(4) if k1 != 0 else rho                       # xi_{k+1} = B eta_{k1}
        H[s0, s0] += Kd/h; H[s1, s1] += B.T@Kd@B/h; H[s0, s1] -= Kd@B/h; H[s1, s0] -= B.T@Kd/h
        qk = Q[k].reshape(3, 2); U2 = np.zeros((6, 6))
        for i in range(3):
            for j in range(i+1, 3):
                d = qk[j]-qk[i]; r = np.sqrt(d@d); G = m[i]*m[j]*(3*np.outer(d, d)/r**5-np.eye(2)/r**3)
                for (a, sa) in ((i, -1), (j, 1)):
                    for (b, sb) in ((i, -1), (j, 1)): U2[2*a:2*a+2, 2*b:2*b+2] += sa*sb*G
        H[s0, s0] += h*P.T@U2@P
    return eigh(H, eigvals_only=True, subset_by_index=[0, nev-1])/h, clos

def report(tag, x0, tau, theta, m, Ns):
    ev = {}
    for N in Ns:
        ev[N], clos = twisted_index(x0, tau, theta, m, N)
    a, b = ev[Ns[0]], ev[Ns[1]]
    # genuine: |b| > 0.5|a| (zero modes shrink by 4 when N doubles); negative genuine ones are the index
    gen = [(u, v) for u, v in zip(a, b) if abs(v) > 0.5*abs(u)]
    zero = [(u, v) for u, v in zip(a, b) if abs(v) <= 0.5*abs(u)]
    ind = sum(1 for u, v in gen if v < 0)
    print(f"{tag}: closure {clos:.1e}; N={Ns}")
    print("     lowest ev/h  N1:", np.array2string(a[:7], precision=5, max_line_width=200))
    print("     lowest ev/h  N2:", np.array2string(b[:7], precision=5, max_line_width=200))
    print(f"     zero modes found among the lowest 14: {len(zero)};  smallest genuine |ev| = {min(abs(v) for u, v in gen):.3e};  INDEX = {ind}", flush=True)
    return ind

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "AB"
    if "A" in which:
        print("(A) Henon's rotating eights, equal masses.  Law K: ind even and constant (= 2).")
        fam = json.load(open(os.path.join(here, 'craftsman_T013_roteight.json')))
        m = np.ones(3)
        targets = [0.0, 0.4, 0.856, 1.5, 1.971, 2.5, 3.08, 3.814]
        for tg in targets:
            o = min(fam, key=lambda r: abs(r['theta']-tg))
            x0 = np.array(o['x']); th = o['theta']
            # sign of the twist: test both
            best = None
            for sgn in (+1, -1):
                xe = solve_ivp(field, (0, o['T']), x0, args=(m,), rtol=1e-12, atol=1e-13, method='DOP853').y[:, -1]
                c, s = np.cos(sgn*th), np.sin(sgn*th); R6 = np.kron(np.eye(3), np.array([[c, -s], [s, c]]))
                e = np.abs(xe[:6]-R6@x0[:6]).max()
                if best is None or e < best[0]: best = (e, sgn)
            Ns = (800, 1600) if o['rmin'] > 0.2 else (1600, 3200)
            Delta = (2-o['a'][0])*(2-o['b'][0])
            ind = report(f"  theta={th:.4f} T*={o['Ts']:.6f} L*={o['Ls']:+.5f} rmin={o['rmin']:.3f} det(1-P)={Delta:+.4f}", x0, o['T'], best[1]*th, m, Ns)
    if "B" in which:
        print("(B) hierarchical family, masses (0.3,1,2) (skeptic_T011).  Law K: ind even on both sides of the L* turning point, and constant.")
        from skeptic_T011_hier_lib import data
        m = np.array([0.3, 1.0, 2.0]); zs = np.load(os.path.join(here, 'skeptic_T011_fold_z.npy'))
        for i in (30, 60, 78, 84, 90, 102, 126, 162):
            d = data(zs[i][0], zs[i][1:], m)
            x0 = d['y0'][:12]
            ind = report(f"  idx={i} theta={d['theta']:.5f} T*={d['Ts']:.6f} L*={d['Ls']:.8f}", x0, d['T'], d['theta'], m, (800, 1600))
