"""Vertical (out-of-plane) monodromy of planar L=0 periodic orbits, COM-reduced (Jacobi u in R^2):
   u'' = -A(t) u.   Claim: M = I + N, N^2 = 0 (all four multipliers = 1), because x(t), y(t) are periodic
   solutions spanning a Lagrangian plane (omega(x,y) = L = 0).  Tilt form beta(a,b) = omega(N a, b) (symmetric)."""
import csv, numpy as np
from scipy.integrate import solve_ivp
def rhs(t, Y):
    q = Y[:6].reshape(3, 2); a = np.zeros((3, 2))
    d01, d02, d12 = q[1]-q[0], q[2]-q[0], q[2]-q[1]
    k01, k02, k12 = (np.dot(x, x)**-1.5 for x in (d01, d02, d12))
    a[0] = k01*d01 + k02*d02; a[1] = -k01*d01 + k12*d12; a[2] = -k02*d02 - k12*d12
    A = np.array([[2*k01 + 0.5*(k02+k12), np.sqrt(0.75)*(k02-k12)], [np.sqrt(0.75)*(k02-k12), 1.5*(k02+k12)]])
    Phi = Y[12:].reshape(4, 4); Z = np.zeros((4, 4)); Z[:2, 2:] = np.eye(2); Z[2:, :2] = -A
    return np.concatenate([Y[6:12], a.ravel(), (Z @ Phi).ravel()])
J = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]])
rows = list(csv.DictReader(open('council/sessions/20261210-three-body/work/data/liao2017_equal_mass.csv')))
want = [('I.A', '1'), ('I.A', '4'), ('I.B', '1'), ('I.B', '5'), ('I.A', '3'), ('II.C', '189'), ('II.C', '193'), ('I.B', '7'), ('I.A', '2'), ('II.C', '62')]
print("orbit | max|eig(M)-1| | ||N^2||/||N||^2 | eigenvalues of tilt form beta on a complement of Lambda")
for r in rows:
    if (r['cls'], r['n']) in want:
        a, b, T = float(r['v1']), float(r['v2']), float(r['T'])
        y0 = np.concatenate([[-1, 0, 1, 0, 0, 0, a, b, a, b, -2*a, -2*b], np.eye(4).ravel()])
        s = solve_ivp(rhs, [0, T], y0, method='DOP853', rtol=1e-13, atol=1e-13)
        M = s.y[12:, -1].reshape(4, 4); N = M - np.eye(4)
        beta = N.T @ J            # beta(a,b) = omega(Na,b) = (Na)^T J b
        beta = 0.5*(beta + beta.T)
        ev = np.linalg.eigvalsh(beta)
        print("%s_%s | %.1e | %.1e | %s" % (r['cls'], r['n'], np.max(np.abs(np.linalg.eigvals(M) - 1)), np.linalg.norm(N @ N)/np.linalg.norm(N)**2, np.array2string(ev, precision=4)))
