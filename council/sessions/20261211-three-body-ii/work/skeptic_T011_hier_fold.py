"""SKEPTIC T011: the first law THROUGH folds.  Pseudo-arclength continuation of the symmetric
family (unknowns z=(D,t1,w,W), three equations), so that neither D nor theta need be a good parameter.
Law tested in parameter-free form:  dT*/ds = (1/2) L* dtheta/ds  along the curve (s = arclength-like
parameter), by cubic splines in s, and in integrated form."""
import numpy as np, sys
from scipy.optimize import root
from scipy.interpolate import CubicSpline
from skeptic_T011_hier_lib import *

def F(z, m):
    return residual(z[0], z[1], z[2], z[3], m)[0]

def jacF(z, m, h=1e-6):
    J = np.zeros((3, 4))
    for k in range(4):
        e = np.zeros(4); e[k] = h*max(1.0, abs(z[k]))
        J[:, k] = (F(z+e, m) - F(z-e, m))/(2*e[k])
    return J

def tangent(z, m, prev=None):
    J = jacF(z, m)
    _, sv, Vt = np.linalg.svd(J)
    t = Vt[-1]
    if prev is not None and t @ prev < 0: t = -t
    return t, sv

def continue_family(m, z0, t0, ds, nsteps, scale=np.array([1.0, 1.0, 1.0, 1.0])):
    zs = [z0]; t = t0; z = z0; out = []
    for i in range(nsteps):
        zp = z + ds*t
        G = lambda y: np.concatenate([F(y, m), [(y - zp) @ t]])
        s = root(G, zp, method='hybr', tol=1e-14)
        if np.abs(G(s.x)).max() > 1e-11: print("  corrector failed at step", i); break
        z = s.x; t, sv = tangent(z, m, t); zs.append(z)
    return np.array(zs)

def analyse(m, zs, label):
    rows = []; psi = None
    for z in zs:
        d = data(z[0], z[1:], m, psi); psi = d['theta']/2
        rows.append((z[0], d['Ts'], d['theta'], d['Ls'], closure(d, m)))
    A = np.array(rows); n = len(A)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(zs, axis=0), axis=1))])
    cT, cth, cL = CubicSpline(s, A[:,1]), CubicSpline(s, A[:,2]), CubicSpline(s, A[:,3])
    print(f"{label}: masses {m}, {n} points, max closure {A[:,4].max():.1e}")
    print(f"  D range {A[:,0].min():.4f}..{A[:,0].max():.4f}; theta range {A[:,2].min():.4f}..{A[:,2].max():.4f}; "
          f"L* range {A[:,3].min():.4f}..{A[:,3].max():.4f}; T* range {A[:,1].min():.4f}..{A[:,1].max():.4f}")
    # sign changes = folds
    for name, col in (("D", 0), ("theta", 2), ("L*", 3), ("T*", 1)):
        dd = np.diff(A[:, col]); k = np.where(dd[:-1]*dd[1:] < 0)[0]
        print(f"  turning points of {name}: {len(k)}" + ("  at D~" + ", ".join(f"{A[j+1,0]:.4f}" for j in k) if len(k) else ""))
    # derivative form on interior points (skip spline ends)
    idx = np.arange(4, n-4)
    lhs = cT(s[idx], 1); rhs = 0.5*A[idx,3]*cth(s[idx], 1)
    sc = np.abs(cth(s[idx], 1)).max()*np.abs(A[:,3]).max()/2
    print(f"  max |dT*/ds - (1/2)L* dtheta/ds| / scale = {np.abs(lhs-rhs).max()/sc:.2e}  (cubic-spline accuracy)")
    # integrated form: Gauss-Legendre on each spline panel
    xg, wg = np.polynomial.legendre.leggauss(4); I = 0.0
    for a, b in zip(s[:-1], s[1:]):
        x = 0.5*(a+b) + 0.5*(b-a)*xg
        I += 0.5*(b-a)*np.sum(wg*0.5*cL(x)*cth(x, 1))
    print(f"  integrated: T*(end)-T*(start) = {A[-1,1]-A[0,1]:+.10f}   (1/2) int L* dtheta = {I:+.10f}   diff = {A[-1,1]-A[0,1]-I:+.1e}")
    return A

if __name__ == "__main__":
    m = np.array([0.3, 1.0, 2.0])
    g = np.array(guess(6.0, m, +1)); u, res = solve_D(6.0, m, g)
    z0 = np.array([6.0, *u]); t0, sv = tangent(z0, m); 
    if t0[0] > 0: t0 = -t0            # go towards smaller D
    zs = continue_family(m, z0, t0, 0.04, 420)
    A = analyse(m, zs, "family P(0.3,1,2), continued from D=6 downwards")
    np.save('skeptic_T011_fold_z.npy', zs)   # (git-ignored) input of skeptic_T011_turning.py
