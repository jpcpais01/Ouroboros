"""CRAFTSMAN T018: brute-force Morse index on fine collision-adapted grids (sparse Hessian, shift-invert Lanczos), with the
convergence in N shown: the uniform-in-s grid from the integrator at step h0; eigenvalues of W^{-1/2} H W^{-1/2}.
usage: python3 craftsman_T018_morse_brute_sparse.py <key> <h0 list>"""
import numpy as np, sys, os, csv
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T018_morse as MO
from scipy.integrate import solve_ivp
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
m = np.ones(3)
rows = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2017_equal_mass.csv')))}
def lowest(x0, T, h0, nev=24, sigma=-0.02):
    t, B, xe, M = MO.flowtraj(x0, m, T, h0)
    tk = np.concatenate([[0.0], t[:-1]]); N = len(tk)
    sol = solve_ivp(lambda s, y: L3.field(y, m), (0, T), x0, t_eval=tk, rtol=1e-12, atol=1e-13, method='DOP853')
    Q = sol.y[:6].T; hk = np.diff(np.concatenate([tk, [T]])); w = 0.5*(hk+np.roll(hk, 1)); P = MO.relbasis(m)
    Kd = P.T@np.diag(np.repeat(m, 2))@P
    I, J, V = [], [], []
    def add(r0, c0, blk):
        for a in range(4):
            for b in range(4): I.append(r0+a); J.append(c0+b); V.append(blk[a, b])
    for k in range(N):
        k1 = (k+1) % N
        add(4*k, 4*k, Kd/hk[k]); add(4*k1, 4*k1, Kd/hk[k]); add(4*k, 4*k1, -Kd/hk[k]); add(4*k1, 4*k, -Kd/hk[k])
        qk = Q[k].reshape(3, 2); U2 = np.zeros((6, 6))
        for i in range(3):
            for j in range(i+1, 3):
                d = qk[j]-qk[i]; r = np.linalg.norm(d); G = m[i]*m[j]*(3*np.outer(d, d)/r**5-np.eye(2)/r**3)
                for (a, sa) in ((i, -1), (j, 1)):
                    for (b, sb) in ((i, -1), (j, 1)): U2[2*a:2*a+2, 2*b:2*b+2] += sa*sb*G
        add(4*k, 4*k, w[k]*P.T@U2@P)
    H = sp.csc_matrix((V, (I, J)), shape=(4*N, 4*N)); d = sp.diags(1/np.sqrt(np.repeat(w, 4))); H = (d@H@d).tocsc()
    ev = np.sort(eigsh(H, k=nev, sigma=sigma, which='LM', return_eigenvectors=False))
    return ev, N
key = sys.argv[1]; r = rows[key]; vx, vy, T = float(r['v1']), float(r['v2']), float(r['T'])
x = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy])
x, T, res, aux = L3.newton(x, T, 0.0, m, h=0.005, E0=L3.energy(x, m))
for h0 in [float(u) for u in sys.argv[2].split(',')]:
    ev, N = lowest(x, T, h0)
    print(f"{key} N={N}: {np.sum(ev < -1e-3)} eigenvalues < -1e-3, {np.sum(np.abs(ev) <= 1e-3)} in [-1e-3, 1e-3]; lowest:", np.array2string(ev[:15], precision=5, max_line_width=250), flush=True)
