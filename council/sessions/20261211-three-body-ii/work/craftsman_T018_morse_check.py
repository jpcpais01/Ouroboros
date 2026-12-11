"""CRAFTSMAN T018: validation of craftsman_T018_morse.py.
(1) Lagrange circular equilateral solution, equal masses: the absolute minimiser of the action on planar T-periodic loops => ind 0.
(2) Brute force: Hessian of the discretised action (midpoint rule, N points, periodic) at the eight; count eigenvalues < -tol."""
import numpy as np, sys, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T018_morse as MO
from scipy.integrate import solve_ivp
m = np.ones(3)
# (1) Lagrange
r = 1.0; w = np.sqrt(1/(np.sqrt(3)*r**3)); T = 2*np.pi/w
q = np.array([[r*np.cos(a), r*np.sin(a)] for a in (0.3, 0.3+2*np.pi/3, 0.3+4*np.pi/3)]); v = w*np.stack([-q[:, 1], q[:, 0]], 1)
x = np.concatenate([q.ravel(), v.ravel()])
for nb, r_ in enumerate(MO.morse(x, m, T, 0.005, nb=3)):
    print('Lagrange (theta = 2pi loop = periodic): nconj=%d q=%s ind=%d condB=%.1e closure=%.1e' % (r_['nconj'], r_['q'], r_['ind'], r_['condB'], np.linalg.norm(r_['xe']-x)))

# (2) brute-force Hessian
def brute(x0, T, N):
    def rhs(t, y): return L3.field(y, m)
    ts = np.linspace(0, T, N, endpoint=False)
    sol = solve_ivp(rhs, (0, T), x0, t_eval=ts, rtol=1e-12, atol=1e-13, method='DOP853')
    Q = sol.y[:6].T                      # N x 6
    h = T/N; n = 6*N
    H = np.zeros((n, n))
    # action S = sum_k [ sum m |q_{k+1}-q_k|^2/(2h) + h U(q_k) ]  (rectangle rule on a periodic grid: spectrally accurate for U)
    mm = np.repeat(m, 2)
    for k in range(N):
        k1 = (k+1) % N
        for i in range(6):
            H[6*k+i, 6*k+i] += 2*mm[i]/h; H[6*k+i, 6*k1+i] -= mm[i]/h; H[6*k1+i, 6*k+i] -= mm[i]/h
        # Hessian of U = sum m_i m_j / r_ij  (S has +U)
        qk = Q[k].reshape(3, 2)
        for i in range(3):
            for j in range(i+1, 3):
                d = qk[j]-qk[i]; r2 = d@d; r = np.sqrt(r2)
                G = m[i]*m[j]*(3*np.outer(d, d)/r**5 - np.eye(2)/r**3)        # d^2 (1/r) / d d^2
                for (a, sa) in ((i, -1), (j, 1)):
                    for (b, sb) in ((i, -1), (j, 1)):
                        H[6*k+2*a:6*k+2*a+2, 6*k+2*b:6*k+2*b+2] += h*sa*sb*G
    # remove centre of mass: project on sum m dq = 0 at every node
    P = MO.relbasis(m); PP = np.kron(np.eye(N), P)
    Hr = PP.T@H@PP
    ev = np.linalg.eigvalsh(Hr)
    return ev
x8 = np.array([-1, 0, 1, 0, 0, 0, 0.3471168881, 0.5327249454, 0.3471168881, 0.5327249454, -2*0.3471168881, -2*0.5327249454]); T8 = 6.3259139829
for N in (300, 600):
    ev = brute(x8, T8, N); print('eight brute N=%d: lowest eigenvalues' % N, ev[:8])
for N in (300, 600):
    ev = brute(x, T, N); print('Lagrange brute N=%d: lowest eigenvalues' % N, ev[:8])
