"""HERETIC T022. The in-plane tumbling tensor as a contour integral in complex time.

Claim (proved in the turn, Lemma 2): for a non-collinear planar L=0 periodic orbit, t -> Iin(t)^{-1}
(Iin = I*1 - G = in-plane block of the 3D inertia tensor) is meromorphic near the real axis with
double poles at the syzygies and ZERO residues, so
    B_par = f.p. oint Iin^{-1} dt = int_0^T Iin(t + i*eta)^{-1} dt     (any small eta != 0)
is real, symmetric and independent of eta.  Test on the figure-eight (equal masses):
T016 values from the 18x18 monodromy: b* = -3.934852 (long axis), +1.460013 (short axis).
Also: the residue of Iin^{-1} at each syzygy, by a small circle around it (should be 0).
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares, brentq

m = np.array([1.0, 1.0, 1.0])
TOL = dict(method='DOP853', rtol=1e-13, atol=1e-14)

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

def ic(p1, p2):
    return np.array([-1, 0, 1, 0, 0, 0, p1, p2, p1, p2, -2*p1, -2*p2], dtype=complex)

# polish the eight: unknowns (p1, p2, T), residual = closure of the 12-dimensional state
def closure(z):
    s = solve_ivp(rhs, [0, z[2]], ic(z[0], z[1]), **TOL)
    return (s.y[:, -1] - ic(z[0], z[1])).real
z = least_squares(closure, [0.3471128135672417, 0.532726851767674, 6.3259], xtol=1e-15, ftol=1e-15, gtol=1e-15).x
p1, p2, T = z
y0 = ic(p1, p2)
print(f"polished eight: p1 = {p1:.13f}, p2 = {p2:.13f}, T = {T:.12f}, closure {np.abs(closure(z)).max():.1e}")
q = y0[:6].reshape(3, 2).real; v = y0[6:].reshape(3, 2).real
K = 0.5*np.sum(m[:, None]*v**2)
U = sum(m[i]*m[j]/np.linalg.norm(q[i]-q[j]) for i in range(3) for j in range(i+1, 3))
E = K - U
print("E =", E, " L =", np.sum(m*(q[:, 0]*v[:, 1]-q[:, 1]*v[:, 0])), " T* = T|E|^1.5 =", T*(-E)**1.5)

def Iin_inv(y):
    qq = y[:6].reshape(3, 2)
    G = sum(m[i]*np.outer(qq[i], qq[i]) for i in range(3))
    return np.linalg.inv(np.trace(G)*np.eye(2) - G)

def Bpar(eta):
    # go up the imaginary direction, then along the real direction, integrating Iin^{-1}
    up = solve_ivp(lambda t, y: rhs(t, y, 1j), [0, eta], y0, **TOL)
    y1 = up.y[:, -1]
    rhs2 = lambda t, Y: np.concatenate([rhs(t, Y[:12]), Iin_inv(Y[:12]).ravel()])
    s = solve_ivp(rhs2, [0, T], np.concatenate([y1, np.zeros(4, dtype=complex)]), **TOL)
    return s.y[12:, -1].reshape(2, 2), np.abs(s.y[:12, -1] - y1).max()

ref = None
for eta in (0.04, 0.08, -0.08, 0.15):
    B, clo = Bpar(eta)
    w, V = np.linalg.eigh(B.real)
    if ref is None: ref = B
    print(f"\neta = {eta:+.2f}: closure {clo:.1e}; max|Im B| = {np.abs(B.imag).max():.1e}; asym = {abs(B[0,1]-B[1,0]):.1e};"
          f" |B - B(0.04)| = {np.abs(B-ref).max():.1e}")
    print("  B_par =", np.array2string(B.real, precision=10))
    print("  eigenvalues b =", w, "  b* = b/sqrt|E| =", w/np.sqrt(-E))
    print("  axes (columns) =", np.array2string(V, precision=6).replace('\n', ' '))

# residues at the syzygies: zeros of Delta on the real orbit, then a circle of radius r around each
def area(y):
    qq = y[:6].reshape(3, 2).real
    a, b = qq[1]-qq[0], qq[2]-qq[0]
    return a[0]*b[1]-a[1]*b[0]
sol = solve_ivp(rhs, [0, T], y0, dense_output=True, **TOL)
ts = np.linspace(1e-3, T+1e-3, 4001)
ar = np.array([area(sol.sol(t % T)) for t in ts])
syz = [brentq(lambda t: area(sol.sol(t % T)), ts[k], ts[k+1], xtol=1e-14) for k in range(len(ts)-1) if ar[k]*ar[k+1] < 0]
print(f"\n{len(syz)} syzygies per period at t =", np.array2string(np.array(syz) % T, precision=6))
r = 0.05
for tsz in syz:
    ystart = sol.sol((tsz + r) % T).astype(complex)
    f = lambda ph, Y: 1j*r*np.exp(1j*ph)*np.concatenate([rhs(0, Y[:12]), Iin_inv(Y[:12]).ravel()])
    s = solve_ivp(f, [0, 2*np.pi], np.concatenate([ystart, np.zeros(4, dtype=complex)]), **TOL)
    res = s.y[12:, -1].reshape(2, 2)/(2j*np.pi)
    # size of the double pole for scale: coefficient k in k/(t-ts)^2 ~ |Iin^{-1}| r^2
    scale = np.abs(Iin_inv(ystart)).max()*r*r
    print(f"  t_s = {tsz % T:.6f}: |residue| = {np.abs(res).max():.1e}   (double-pole coefficient ~ {scale:.3f})")

# rigid part of chi for comparison: oint dt / I
sI = solve_ivp(lambda t, Y: np.concatenate([rhs(t, Y[:12]), [1/np.sum(m[:, None]*(Y[:6].reshape(3,2))**2)]]),
               [0, T], np.concatenate([y0, [0]]), **TOL)
print("\nrigid part of chi: oint dt/I =", sI.y[12, -1].real, " ; in * units:", sI.y[12, -1].real/np.sqrt(-E),
      " (chi* of the eight = -14.364051: the rest is the shape response)")
