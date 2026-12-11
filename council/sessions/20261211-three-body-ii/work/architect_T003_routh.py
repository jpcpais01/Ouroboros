"""ARCHITECT T003: numerical check of the Gascheau-Routh quartic for the Lagrange relative equilibrium,
any masses, force m_i m_j / r^(alpha+1) (Newton: alpha=1).  Claim: the 12x12 linearisation in the rotating
frame has characteristic polynomial
   lam^2 (lam^2+w^2)^2 (lam^2+(2-alpha) w^2) * ( lam^4 + (2-alpha) w^2 lam^2 + 3 (2+alpha)^2 sigma2/(4 M^2) w^4 ),
w^2 = M / s^(alpha+2).  Stable (distinct imaginary roots of the quartic) iff sigma2/M^2 < (1/3)((2-alpha)/(2+alpha))^2;
Newton: 27 sigma2 < M^2."""
import numpy as np
rng = np.random.default_rng(7)
J = np.array([[0., -1.], [1., 0.]])
def lin(m, al, s=1.0):
    M = m.sum(); w = np.sqrt(M / s ** (al + 2))
    q = s * np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2]]); q = q - (m[:, None] * q).sum(0) / M
    def acc(y):
        y = y.reshape(3, 2); a = np.zeros((3, 2))
        for i in range(3):
            for j in range(3):
                if i != j:
                    d = y[j] - y[i]; a[i] += m[j] * d / np.dot(d, d) ** ((al + 2) / 2)
        return (a + w * w * y).ravel()
    assert np.abs(acc(q.ravel())).max() < 1e-12      # it IS an equilibrium of the rotating frame
    h = 1e-6; D = np.zeros((6, 6))
    for k in range(6):
        e = np.zeros(6); e[k] = h
        D[:, k] = (acc(q.ravel() + e) - acc(q.ravel() - e)) / (2 * h)
    C = -2 * w * np.kron(np.eye(3), J)                 # Coriolis: y'' = acc(y) - 2 w J y'
    A = np.block([[np.zeros((6, 6)), np.eye(6)], [D, C]])
    return A, w
for trial in range(6):
    m = rng.uniform(0.05, 3, 3); al = [1.0, 1.0, 1.0, 0.5, 1.5, 1.9][trial]
    if trial == 1: m = np.array([1., 1., 1.])
    if trial == 2: m = np.array([100., 1., 0.5])
    A, w = lin(m, al); M = m.sum(); s2 = m[0]*m[1] + m[0]*m[2] + m[1]*m[2]
    pc = np.poly(A)
    quart = np.array([1, 0, (2 - al) * w**2, 0, 3 * (2 + al)**2 * s2 / (4 * M**2) * w**4])
    pred = np.polymul(np.polymul([1, 0, 0], np.polymul(np.polymul([1, 0, w*w], [1, 0, w*w]), [1, 0, (2 - al)*w*w])), quart)
    err = np.abs(pc - pred).max() / np.abs(pred).max()
    stable_pred = s2 / M**2 < ((2 - al) / (2 + al))**2 / 3
    stable_num = np.abs(np.linalg.eigvals(A).real).max() < 1e-4
    print("m=%s alpha=%.1f  charpoly rel.err=%.1e  27*s2/M^2=%.4f  stable: predicted %s, numeric %s"
          % (np.round(m, 3), al, err, 27 * s2 / M**2, stable_pred, stable_num))
