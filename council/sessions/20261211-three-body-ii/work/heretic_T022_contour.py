"""HERETIC T022. The in-plane tumbling tensor as a contour integral in complex time.

Claim (proved in the turn): for a non-collinear planar L=0 periodic orbit, t -> Iin(t)^{-1}
(Iin = I*1 - G = in-plane block of the 3D inertia tensor) is meromorphic near the real axis with
double poles at the syzygies and ZERO residues, so
    B_par = f.p. oint Iin^{-1} dt = int_0^T Iin(t + i*eta)^{-1} dt     (any small eta != 0)
is real, symmetric and independent of eta.  Test on the figure-eight (equal masses):
T016 values from the 18x18 monodromy: b* = -3.934852 (long axis), +1.460013 (short axis).
"""
import numpy as np
from scipy.integrate import solve_ivp

m = np.array([1.0, 1.0, 1.0])
p1, p2 = 0.3471128135672417, 0.532726851767674
T = 6.3250  # refined below
y0 = np.array([-1, 0, 1, 0, 0, 0, p1, p2, p1, p2, -2*p1, -2*p2], dtype=complex)

def rhs(t, y, dirn=1.0):
    q = y[:6].reshape(3, 2); v = y[6:].reshape(3, 2)
    a = np.zeros((3, 2), dtype=complex)
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j] - q[i]
                r2 = d[0]*d[0] + d[1]*d[1]          # analytic continuation: no conjugation
                a[i] += m[j]*d/(r2*np.sqrt(r2))
    return dirn*np.concatenate([v.ravel(), a.ravel()])

# period: refine by real integration (closure)
from scipy.optimize import brentq
def close(Tt):
    s = solve_ivp(rhs, [0, Tt], y0, method='DOP853', rtol=1e-13, atol=1e-13)
    return (s.y[1, -1]).real   # y1 returns to 0
T = brentq(close, 6.30, 6.35, xtol=1e-13)
s = solve_ivp(rhs, [0, T], y0, method='DOP853', rtol=1e-13, atol=1e-13)
print("period T =", T, " closure error", np.abs(s.y[:, -1] - y0).max())
q = y0[:6].reshape(3, 2).real; v = y0[6:].reshape(3, 2).real
K = 0.5*np.sum(m[:, None]*v**2)
U = sum(m[i]*m[j]/np.linalg.norm(q[i]-q[j]) for i in range(3) for j in range(i+1, 3))
E = K - U
print("E =", E, " L =", np.sum(m*(q[:, 0]*v[:, 1]-q[:, 1]*v[:, 0])))

def Bpar(eta):
    # go up the imaginary direction, then along the real direction, integrating Iin^{-1}
    up = solve_ivp(lambda t, y: rhs(t, y, 1j), [0, eta], y0, method='DOP853', rtol=1e-13, atol=1e-13)
    y1 = up.y[:, -1]
    def rhs2(t, Y):
        y = Y[:12]
        qq = y[:6].reshape(3, 2)
        G = sum(m[i]*np.outer(qq[i], qq[i]) for i in range(3))
        Iin = np.trace(G)*np.eye(2) - G
        return np.concatenate([rhs(t, y), np.linalg.inv(Iin).ravel()])
    Y0 = np.concatenate([y1, np.zeros(4, dtype=complex)])
    s = solve_ivp(rhs2, [0, T], Y0, method='DOP853', rtol=1e-13, atol=1e-13)
    return s.y[12:, -1].reshape(2, 2), np.abs(s.y[:12, -1] - y1).max()

for eta in (0.04, 0.08, -0.08, 0.15):
    B, clo = Bpar(eta)
    print(f"\neta = {eta:+.2f}: closure {clo:.1e}")
    print("  B_par =", np.array2string(B, precision=9))
    print("  max |Im| =", np.abs(B.imag).max(), " asym =", abs(B[0, 1]-B[1, 0]))
    w, V = np.linalg.eigh(B.real)
    print("  eigenvalues b =", w, "  b* = b/sqrt|E| =", w/np.sqrt(-E))
    print("  axes (columns) =", np.array2string(V, precision=6))
# rigid part of chi for comparison: oint dt / I
sI = solve_ivp(lambda t, Y: np.concatenate([rhs(t, Y[:12]), [1/np.sum(m[:, None]*(Y[:6].reshape(3,2))**2)]]),
               [0, T], np.concatenate([y0, [0]]), method='DOP853', rtol=1e-13, atol=1e-13)
print("\nrigid part of chi: oint dt/I =", sI.y[12, -1].real, " ; in * units:", sI.y[12, -1].real/np.sqrt(-E),
      " (chi* of the eight = -14.364051: the rest is the shape response)")
