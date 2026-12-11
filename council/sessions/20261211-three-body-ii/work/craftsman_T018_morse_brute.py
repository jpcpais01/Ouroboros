"""CRAFTSMAN T018: brute-force Morse index (discretised action Hessian, uniform periodic grid, centre of mass removed) of
catalogue orbits, as an independent check of craftsman_T018_morse.py.  Eigenvalues are reported divided by h = T/N: a genuine
eigenvalue converges to a constant, the two symmetry zero modes go to 0 like h^2."""
import numpy as np, sys, os, csv
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T018_morse as MO
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
m = np.ones(3)
def brute(x0, T, N, nev=24):
    ts = np.linspace(0, T, N, endpoint=False)
    sol = solve_ivp(lambda t, y: L3.field(y, m), (0, T), x0, t_eval=ts, rtol=1e-12, atol=1e-13, method='DOP853')
    Q = sol.y[:6].T; h = T/N; P = MO.relbasis(m)                   # 6x4
    n = 4*N; H = np.zeros((n, n)); Kd = P.T@np.diag(np.repeat(m, 2))@P
    for k in range(N):
        k1 = (k+1) % N; s = slice(4*k, 4*k+4); s1 = slice(4*k1, 4*k1+4)
        H[s, s] += 2*Kd/h; H[s, s1] -= Kd/h; H[s1, s] -= Kd/h
        qk = Q[k].reshape(3, 2); U2 = np.zeros((6, 6))
        for i in range(3):
            for j in range(i+1, 3):
                d = qk[j]-qk[i]; r2 = d@d; r = np.sqrt(r2); G = m[i]*m[j]*(3*np.outer(d, d)/r**5-np.eye(2)/r**3)
                for (a, sa) in ((i, -1), (j, 1)):
                    for (b, sb) in ((i, -1), (j, 1)): U2[2*a:2*a+2, 2*b:2*b+2] += sa*sb*G
        H[s, s] += h*P.T@U2@P
    return eigh(H, eigvals_only=True, subset_by_index=[0, nev-1])/h
rows = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2017_equal_mass.csv')))}
for key in ([] if len(sys.argv) > 3 else sys.argv[1].split(","))  :  #(','):
    r = rows[key]; vx, vy, T = float(r['v1']), float(r['v2']), float(r['T'])
    x = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy])
    for N in [int(u) for u in sys.argv[2].split(',')]:
        ev = brute(x, T, N); neg = ev[ev < 0]
        print(f"{key} T={T:.4f} N={N}: eigenvalues/h, lowest 16:", np.array2string(ev[:16], precision=4, max_line_width=250), flush=True)

def brute_adaptive(x0, T, h0, nev=30):
    """same on the integrator's own collision-adapted time grid t_k (from flowtraj):  S = sum_k m|q_{k+1}-q_k|^2/(2 h_k) + w_k U(q_k),
    w_k = (h_{k-1}+h_k)/2.  Returned: eigenvalues of W^{-1/2} H W^{-1/2} (generalised problem H v = lambda W v, W = diag(w_k)):
    these approximate the spectrum of the Jacobi operator in L^2(dt), so zero modes ~ 0 and the count of negatives is the index."""
    t, B, xe, M = MO.flowtraj(x0, m, T, h0)
    tk = np.concatenate([[0.0], t[:-1]]); N = len(tk)
    sol = solve_ivp(lambda s, y: L3.field(y, m), (0, T), x0, t_eval=tk, rtol=1e-12, atol=1e-13, method='DOP853')
    Q = sol.y[:6].T; hk = np.diff(np.concatenate([tk, [T]])); w = 0.5*(hk+np.roll(hk, 1)); P = MO.relbasis(m)
    n = 4*N; H = np.zeros((n, n)); Kd = P.T@np.diag(np.repeat(m, 2))@P
    for k in range(N):
        k1 = (k+1) % N; s = slice(4*k, 4*k+4); s1 = slice(4*k1, 4*k1+4)
        H[s, s] += Kd/hk[k]; H[s1, s1] += Kd/hk[k]; H[s, s1] -= Kd/hk[k]; H[s1, s] -= Kd/hk[k]
        qk = Q[k].reshape(3, 2); U2 = np.zeros((6, 6))
        for i in range(3):
            for j in range(i+1, 3):
                d = qk[j]-qk[i]; r2 = d@d; r = np.sqrt(r2); G = m[i]*m[j]*(3*np.outer(d, d)/r**5-np.eye(2)/r**3)
                for (a, sa) in ((i, -1), (j, 1)):
                    for (b, sb) in ((i, -1), (j, 1)): U2[2*a:2*a+2, 2*b:2*b+2] += sa*sb*G
        H[s, s] += w[k]*P.T@U2@P
    d = 1/np.sqrt(np.repeat(w, 4)); H = H*d[:, None]*d[None, :]
    return eigh(H, eigvals_only=True, subset_by_index=[0, nev-1]), N
if len(sys.argv) > 3 and sys.argv[3] == 'adaptive':
    for key in sys.argv[1].split(','):
        r = rows[key]; vx, vy, T = float(r['v1']), float(r['v2']), float(r['T'])
        x = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy])
        for h0 in [float(u) for u in sys.argv[4].split(',')]:
            ev, N = brute_adaptive(x, T, h0)
            print(f"{key} T={T:.4f} adaptive grid N={N}: #(ev < -1e-3) = {np.sum(ev < -1e-3)}, #|ev| < 1e-3 = {np.sum(np.abs(ev) < 1e-3)}; lowest 14:", np.array2string(ev[:14], precision=5, max_line_width=250), flush=True)
