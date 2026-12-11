"""SKEPTIC T020: a mechanism for CRAFTSMAN's 'marginal population' (T017 par. 3b): class-I orbits that nearly collide have an index 2 -+ 1e-5.
Hypothesis.  A class-I orbit has x(t+T/2) = g x(t) with g a reflection (times a permutation).  If g maps the pair (i,j) to itself, the
pair's relative angular momentum l_ij = (q_i-q_j) ^ (v_i-v_j) obeys l_ij(t+T/2) = -l_ij(t).  If the pair is a long-lived binary that is
only weakly perturbed, l_ij is nearly conserved, so it must be SMALL all the time: the binary is nearly rectilinear, r_min ~ l^2/(2(m_i+m_j)),
and the orbit is a weakly coupled (near-integrable) one, whose slow index is 2 -+ small (Poincare-Birkhoff).
Test on catalogue orbits (Li-Liao 2017, equal masses): for each pair, max |l_ij|, the antisymmetry l(t+T/2) = -l(t), and r_min against
l_peri^2/(2 M_pair (1+e)) ~ l^2/4 at the closest approach.  Read-only use of the session-I catalogue file."""
import numpy as np, csv, os, sys
from scipy.integrate import solve_ivp
here = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(here, '../../20261210-three-body/work/data/')
rl = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(D+'liao2017_equal_mass.csv'))}
def rhs(t, y):
    q = y[:6].reshape(3, 2); a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j]-q[i]; a[i] += d/np.dot(d, d)**1.5
    return np.concatenate([y[6:], a.ravel()])
pairs = [(0, 1), (0, 2), (1, 2)]
print("orbit     T       closure   | pair: max|l|   max|l(t+T/2)+l(t)|  max|l(t+T/2)-l(t)| | r_min  (pair)   l at r_min   l^2/4      binding energy of that pair at r_min")
for key in sys.argv[1:]:
    r = rl[key]; v1 = float(r['v1']); v2 = float(r['v2']); T = float(r['T'])
    x0 = np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1, -2*v2])
    N = 40000
    ts = np.linspace(0, T, 2*N+1)
    sol = solve_ivp(rhs, (0, T), x0, method='DOP853', rtol=1e-12, atol=1e-13, t_eval=ts, dense_output=True)
    Y = sol.y.T; clo = np.linalg.norm(Y[-1]-x0)
    out = "%-8s %8.4f  %.1e |" % (key, T, clo)
    q = Y[:, :6].reshape(-1, 3, 2); v = Y[:, 6:].reshape(-1, 3, 2)
    best = None
    for (i, j) in pairs:
        d = q[:, i]-q[:, j]; w = v[:, i]-v[:, j]
        l = d[:, 0]*w[:, 1]-d[:, 1]*w[:, 0]; rr = np.hypot(d[:, 0], d[:, 1])
        anti = np.abs(l[N:2*N]+l[:N]).max(); sym = np.abs(l[N:2*N]-l[:N]).max()
        out += " (%d%d) %.4f %.1e %.1e |" % (i, j, np.abs(l).max(), anti, sym)
        k = int(np.argmin(rr))
        # refine the minimum with the dense output
        tt = np.linspace(ts[max(k-1, 0)], ts[min(k+1, 2*N)], 20001); yy = sol.sol(tt).T
        dd = yy[:, 2*i:2*i+2]-yy[:, 2*j:2*j+2]; ww = yy[:, 6+2*i:8+2*i]-yy[:, 6+2*j:8+2*j]; r2 = np.hypot(dd[:, 0], dd[:, 1]); kk = int(np.argmin(r2))
        lk = dd[kk, 0]*ww[kk, 1]-dd[kk, 1]*ww[kk, 0]; h = 0.5*(ww[kk]@ww[kk])/2*1.0 - 1.0/r2[kk]      # reduced mass 1/2: e = mu w^2/2 - 1/r
        if best is None or r2[kk] < best[0]: best = (r2[kk], (i, j), lk, 0.25*(ww[kk]@ww[kk]) - 1.0/r2[kk])
    out += " %.3e (%d%d) %+.4e %.3e %+.3f" % (best[0], best[1][0], best[1][1], best[2], best[2]**2/4, best[3])
    print(out, flush=True)
