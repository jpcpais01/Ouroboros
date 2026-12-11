"""HERETIC opening: is the syzygy count a Morse index?
Vertical (out-of-plane) Hessian of the action at a planar periodic orbit, COM-reduced, T-periodic:
   H = -d^2/dt^2 - A(t)  on functions R/TZ -> R^2,   A(t) = Jacobi-reduced weighted Laplacian, weights 1/r_ij^3.
x(t), y(t) (the orbit's own coordinates) lie in ker H; at L=0 they span a Lagrangian plane whose
crossings with the vertical are exactly the syzygies.  Count negative eigenvalues of H (Fourier-Galerkin)
and compare with n_raw."""
import sys, csv, numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, 'council/sessions/20261211-three-body-ii/work')
from heretic_T008_sturm import rhs

def index(a, b, T, N=8192, K=500, P=1):
    y0 = np.array([-1, 0, 1, 0, 0, 0, a, b, a, b, -2*a, -2*b], float)
    sol = solve_ivp(rhs, [0, T], y0, method='DOP853', rtol=1e-12, atol=1e-12, dense_output=True)
    t = np.arange(N) * T / N; Y = sol.sol(t); q = Y[:6].T.reshape(-1, 3, 2)
    d01, d02, d12 = q[:, 1]-q[:, 0], q[:, 2]-q[:, 0], q[:, 2]-q[:, 1]
    k01, k02, k12 = (np.linalg.norm(x, axis=1)**-3 for x in (d01, d02, d12))
    area = d01[:, 0]*d02[:, 1] - d01[:, 1]*d02[:, 0]
    n_raw = np.count_nonzero(np.sign(area[1:]) != np.sign(np.roll(area, -1)[1:])) + 1   # t=0 is a syzygy
    s2, s15 = np.sqrt(2), np.sqrt(1.5)
    # form = k01 (s2 u1)^2 + k02 (s15 u2 + u1/s2)^2 + k12 (s15 u2 - u1/s2)^2
    A11 = 2*k01 + 0.5*(k02 + k12); A22 = 1.5*(k02 + k12); A12 = (s15/s2)*(k02 - k12)
    F = lambda f: np.fft.fft(f) / N
    f11, f22, f12 = F(A11), F(A22), F(A12)
    ks = np.arange(-K, K+1); n = len(ks)
    D = (ks[:, None] - ks[None, :]) % N
    H = np.zeros((2*n, 2*n), complex)
    w = (2*np.pi*ks/(P*T))**2 if P == 1 else None
    H[:n, :n] = np.diag(w) - f11[D]; H[n:, n:] = np.diag(w) - f22[D]
    H[:n, n:] = -f12[D]; H[n:, :n] = -f12[D]
    ev = np.linalg.eigvalsh(H)
    return n_raw, ev

rows = list(csv.DictReader(open('council/sessions/20261210-three-body/work/data/liao2017_equal_mass.csv')))
want = [('I.A', '1'), ('I.A', '4'), ('I.B', '1'), ('I.B', '5'), ('II.C', '189'), ('II.C', '193'), ('I.A', '2'), ('II.C', '62'), ('I.B', '3'), ('II.C', '9')]
print("orbit  T  n_raw | #neg(K=250) #neg(K=500) | eigenvalues nearest 0 (K=500)")
for r in rows:
    if (r['cls'], r['n']) in want:
        a, b, T = float(r['v1']), float(r['v2']), float(r['T'])
        n_raw, ev1 = index(a, b, T, K=250); _, ev2 = index(a, b, T, K=500)
        tol = 1e-5 * (2*np.pi/T)**2
        near = ev2[np.argsort(np.abs(ev2))[:4]]
        print("%s_%s T=%.3f n_raw=%d | %d %d | %s" % (r['cls'], r['n'], T, n_raw, np.sum(ev1 < -tol), np.sum(ev2 < -tol), np.array2string(near, precision=2)))
