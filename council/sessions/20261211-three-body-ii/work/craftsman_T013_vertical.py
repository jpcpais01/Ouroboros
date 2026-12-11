"""CRAFTSMAN T013: the vertical (out-of-plane) frequency of the rotating eights at small theta from data AT the eight:
   (phi_v/theta)^2 -> det(1 - kappa n),   n = tilt matrix of the eight (N = V - 1 maps a complement onto the tilt plane),
   kappa = dL/dtheta along Henon's family.  Derivation: restrict V(theta) to the omega-orthogonal complement of the tilt plane."""
import numpy as np, json, os, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3
R = json.load(open(os.path.join(here, 'craftsman_T013_roteight.json')))
r0 = R[0]; x = np.array(r0['x']); T = r0['T']; m = np.ones(3)
xe, M, V, quad, info = L3.flowvar(x, m, T, 0.005)
X = np.concatenate([x[0:6:2], x[6::2]]); Y = np.concatenate([x[1:6:2], x[7::2]])
W = np.block([[np.zeros((3, 3)), np.eye(3)], [-np.eye(3), np.zeros((3, 3))]])   # omega(u,v) = u^T W v (unit masses)
om = lambda u, v: u @ W @ v
print("omega(X,Y) = L =", om(X, Y), "  |(V-1)X|, |(V-1)Y| =", np.linalg.norm(V@X-X), np.linalg.norm(V@Y-Y))
# u1, u2: centre-of-mass free, omega(X,u1)=1, omega(Y,u1)=0, omega(X,u2)=0, omega(Y,u2)=1  (minimum-norm solutions)
cm = np.array([[1, 1, 1, 0, 0, 0], [0, 0, 0, 1, 1, 1.]])
A = np.vstack([X @ W, Y @ W, cm])
u1 = np.linalg.lstsq(A, np.array([1, 0, 0, 0.]), rcond=None)[0]; u2 = np.linalg.lstsq(A, np.array([0, 1, 0, 0.]), rcond=None)[0]
B = np.vstack([X, Y]).T
n = np.zeros((2, 2))
for j, u in enumerate((u1, u2)):
    cfs, res, *_ = np.linalg.lstsq(B, V@u-u, rcond=None); n[:, j] = cfs
    print(f"   (V-1)u{j+1} = {cfs[0]:+.8f} X {cfs[1]:+.8f} Y, residual {np.linalg.norm(B@cfs-(V@u-u)):.1e}")
print("tilt matrix n =", n.tolist(), " eigenvalues", np.linalg.eigvals(n), " (HERETIC T008 tilt form: -5.15, +4.89 in their normalisation)")
th = np.array([r['theta'] for r in R]); Lu = np.array([r['Ls']/abs(r['E'])**0.5 for r in R])
k = np.searchsorted(th, 0.5); kap = np.linalg.lstsq(np.vstack([th[1:k], th[1:k]**3]).T, Lu[1:k], rcond=None)[0][0]
print("kappa = dL/dtheta at the eight (energy of the Suvakov normalisation) =", kap, "   kappa* = dL*/dtheta =", kap*abs(r0['E'])**0.5)
c = np.array([r['c'] for r in R]); meas = np.linalg.lstsq(np.vstack([th[1:k]**2, th[1:k]**4]).T, 2-c[1:k], rcond=None)[0][0]
for sg in (+1, -1):
    print(f"   det(1 {'-' if sg>0 else '+'} kappa n) = {np.linalg.det(np.eye(2)-sg*kap*n):.8f}")
print("measured lim (2-c)/theta^2 =", meas, "  sqrt =", np.sqrt(meas))
