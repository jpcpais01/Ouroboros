"""CRAFTSMAN T027: brute-force Morse index on TWISTED loops  xi(tau) = R_theta xi(0)  for relative periodic orbits with close approaches:
Hessian of the discretised action on the regularised integrator's own time grid (as craftsman_T018_morse_brute.brute_adaptive), with the
wrap-around kinetic term |R_theta xi_0 - xi_{N-1}|^2/h.  No monodromy enters.  Spectrum of W^{-1/2} H W^{-1/2}; the two symmetry zero
modes go to 0 when the grid is refined, genuine eigenvalues converge.
usage: python3 craftsman_T027_twisted_brute.py <key> <idx,idx,...> [h0,h0,...]"""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T018_morse as MO
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
m = np.ones(3)
def brute(x0, T, theta, h0, nev=16):
    t, B, xe, M = MO.flowtraj(x0, m, T, h0); tk = np.concatenate([[0.0], t[:-1]]); N = len(tk)
    sol = solve_ivp(lambda s, y: L3.field(y, m), (0, T), x0, t_eval=tk, rtol=1e-12, atol=1e-13, method='DOP853')
    Q = sol.y[:6].T; hk = np.diff(np.concatenate([tk, [T]])); w = 0.5*(hk+np.roll(hk, 1)); P = MO.relbasis(m)
    Kd = P.T@np.diag(np.repeat(m, 2))@P; Rp = P.T@np.kron(np.eye(3), L3.rot2(theta))@P
    n = 4*N; H = np.zeros((n, n))
    for k in range(N):
        s = slice(4*k, 4*k+4)
        if k < N-1:
            s1 = slice(4*k+4, 4*k+8); H[s, s] += Kd/hk[k]; H[s1, s1] += Kd/hk[k]; H[s, s1] -= Kd/hk[k]; H[s1, s] -= Kd/hk[k]
        else:
            s0 = slice(0, 4); H[s, s] += Kd/hk[k]; H[s0, s0] += Rp.T@Kd@Rp/hk[k]; H[s, s0] -= Kd@Rp/hk[k]; H[s0, s] -= Rp.T@Kd/hk[k]
        qk = Q[k].reshape(3, 2); U2 = np.zeros((6, 6))
        for i in range(3):
            for j in range(i+1, 3):
                d = qk[j]-qk[i]; r = np.sqrt(d@d); G = m[i]*m[j]*(3*np.outer(d, d)/r**5-np.eye(2)/r**3)
                for (a, sa) in ((i, -1), (j, 1)):
                    for (b, sb) in ((i, -1), (j, 1)): U2[2*a:2*a+2, 2*b:2*b+2] += sa*sb*G
        H[s, s] += w[k]*P.T@U2@P
    d = 1/np.sqrt(np.repeat(w, 4)); H = H*d[:, None]*d[None, :]
    return eigh(H, eigvals_only=True, subset_by_index=[0, nev-1]), N
key = sys.argv[1]; R = json.load(open(os.path.join(here, f'craftsman_T027_thetafold_{key}.json')))
hs = [float(u) for u in sys.argv[3].split(',')] if len(sys.argv) > 3 else [0.02, 0.01]
for k in [int(u) for u in sys.argv[2].split(',')]:
    r = R[k]; x = np.array(r['x']); prev = None
    print(f"{key} idx {k}: theta={r['theta']:.6f} L*={r['Ls']:.6f} rmin={r['rmin']:.4f}")
    for h0 in hs:
        ev, N = brute(x, r['T'], r['theta'], h0)
        print(f"   grid N={N}: lowest eigenvalues", np.array2string(ev[:13], precision=4, max_line_width=220), flush=True)
