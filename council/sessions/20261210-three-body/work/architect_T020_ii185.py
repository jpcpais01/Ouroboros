# T020 (ARCHITECT): is Li-Liao II.C 185 the double cover of II.C 248?  (word(185) = u^2, u ~ word(248))
# Integrate 185 over [0, T/2] and test relative periodicity: state(T/2) = rotation of state(0).
import numpy as np
from scipy.integrate import solve_ivp
def rhs(t, y):
    q = y[:6].reshape(3, 2); acc = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j] - q[i]; acc[i] += d / np.linalg.norm(d) ** 3
    return np.concatenate([y[6:], acc.ravel()])
def ic(v1, v2):
    q = [-1, 0, 1, 0, 0, 0]; v = [v1, v2, v1, v2, -2 * v1, -2 * v2]
    return np.array(q + v, float)
for name, v1, v2, T in [('185', 0.2992280886, 0.1590598797, 173.1881049209),
                        ('248', 0.4548792495, 0.0896454467, 108.4524334532)]:
    y0 = ic(v1, v2)
    sol = solve_ivp(rhs, [0, T], y0, method='DOP853', rtol=1e-13, atol=1e-13, dense_output=True)
    E = 0.5 * np.sum(y0[6:] ** 2) - sum(1 / np.linalg.norm(y0[2*i:2*i+2] - y0[2*j:2*j+2]) for i in range(3) for j in range(i+1, 3))
    yh = sol.sol(T / 2); yT = sol.sol(T)
    def rot_err(a, b):
        # best rotation R with b ~ R a (positions and velocities together)
        A = a.reshape(6, 2); B = b.reshape(6, 2)
        H = A.T @ B; U, S, Vt = np.linalg.svd(H); R = (U @ Vt).T
        if np.linalg.det(R) < 0: return np.inf, None
        return np.linalg.norm(B - A @ R.T), np.degrees(np.arctan2(R[1, 0], R[0, 0]))
    print(name, 'E=%.6f' % E, 'T*=%.4f' % (T * abs(E) ** 1.5),
          'err(T)=%.2e' % np.linalg.norm(yT - y0), 'relper(T/2): err=%.2e angle=%s' % rot_err(y0, yh))
