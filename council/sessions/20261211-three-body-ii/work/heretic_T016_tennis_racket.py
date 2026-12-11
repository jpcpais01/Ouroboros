r"""HERETIC T016: does the figure-eight obey Euler's rigid-body equations?  (the tennis-racket test)

Take the planar eight, give it a small angular momentum J in a generic direction (initial state x0 + sum_b a_b Y_b, with
Y_b the generalised eigenvectors of the 3D monodromy, so the state is relative periodic to first order), and integrate
the full spatial three-body problem for N periods.  Once per period find the rotation R_n that best maps the initial
state onto the current one (Kabsch) and record the body-frame momentum j_n = R_n^T J.

Prediction (no free parameter; BB from heretic_T016_eight_tensor.py, i.e. from the L=0 orbit alone):
      R_n^T R_{n+1} = exp([BB j_n]_x),      j_{n+1} = exp(-[BB j_n]_x) j_n     (Euler's free rigid body, 'inverse inertia' BB)
so j.BB.j is conserved, the axes with extreme principal value are stable, and the middle axis (the long axis of the
eight, principal value -4.46) is unstable: j must flip (Dzhanibekov), at rate |J| sqrt((b_max-b_mid)(b_mid-b_min)) per period.
usage: python3 heretic_T016_tennis_racket.py
"""
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from heretic_T016_eight_tensor import eight_state, tensor, rhs, angmom, energy
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
np.set_printoptions(precision=5, suppress=True, linewidth=160)
def kabsch(a, b):
    H = a.T @ b; U, S, Vt = np.linalg.svd(H); d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, d]) @ U.T
    return R, np.linalg.norm(b - a @ R.T)
def rotvec(R):
    ang = np.arccos(np.clip((np.trace(R)-1)/2, -1, 1))
    w = np.array([R[2, 1]-R[1, 2], R[0, 2]-R[2, 0], R[1, 0]-R[0, 1]])
    return w*(0.5 if ang < 1e-8 else ang/(2*np.sin(ang)))
def expm(w):
    th = np.linalg.norm(w)
    if th < 1e-14: return np.eye(3)
    k = w/th; K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(th)*K + (1-np.cos(th))*K @ K

def run(j0, Jmag, N, x0, T, BB, label):
    a = BB @ (Jmag*j0)                       # coefficients of the Y_b: dJ = Jmag*j0
    x = x0 + sum(a[b]*Ys[b] for b in range(3))
    J = angmom(x); ref = x.reshape(6, 3).copy()
    print("\n=== %s: body-frame j0 = %s, |J| = %.4g (actual J = %s), E = %.8f" % (label, j0, Jmag, J, energy(x)))
    js = [J.copy()]; Rs = [np.eye(3)]; res = [0.0]; tn = 0.0; xc = x.copy(); Tn = T
    for n in range(1, N+1):
        s = solve_ivp(rhs, [0, Tn+0.2], xc, args=(3, False), method='DOP853', rtol=1e-12, atol=1e-12, dense_output=True)
        f = lambda t: kabsch(ref, s.sol(t).reshape(6, 3))[1]
        o = minimize_scalar(f, bounds=(Tn-0.15, Tn+0.15), method='bounded', options=dict(xatol=1e-10))
        xc = s.sol(o.x); R, rr = kabsch(ref, xc.reshape(6, 3)); Tn = o.x
        Rs.append(R); js.append(R.T @ J); res.append(rr); tn += o.x
    js = np.array(js)
    # prediction by the Euler map, from j0 and BB only
    pj = [js[0]]; 
    for n in range(N): pj.append(expm(-(BB @ pj[-1])) @ pj[-1])
    pj = np.array(pj)
    # one-step test: measured body-frame rotation vector per period against BB j_n
    one = np.array([rotvec(Rs[n].T @ Rs[n+1]) for n in range(N)]); pred1 = js[:-1] @ BB.T
    err1 = np.linalg.norm(one-pred1, axis=1)/np.linalg.norm(pred1, axis=1)
    inv = np.einsum('ni,ij,nj->n', js, BB, js)
    print("mean period %.8f (T0 = %.8f);  Kabsch residual max %.2e" % (tn/N, T, max(res)))
    print("one-step law  log(R_n^T R_{n+1}) = BB j_n :  relative error median %.2e, max %.2e" % (np.median(err1), err1.max()))
    print("j.BB.j / |J|^2: start %.5f, min %.5f, max %.5f" % (inv[0]/Jmag**2, inv.min()/Jmag**2, inv.max()/Jmag**2))
    print("   n   measured j_n/|J|                 Euler-map prediction               angle between (rad)")
    for n in list(range(0, N+1, max(1, N//12))):
        ang = np.arccos(np.clip(np.dot(js[n], pj[n])/np.dot(js[n], js[n])**0.5/np.dot(pj[n], pj[n])**0.5, -1, 1))
        print("%4d   %s   %s   %.4f" % (n, js[n]/Jmag, pj[n]/Jmag, ang))
    return js, pj

if __name__ == '__main__':
    x0, T = eight_state(0.31)
    BB, Ys, M, clo, _ = tensor(x0, T)
    BB = 0.5*(BB+BB.T); w, V = np.linalg.eigh(BB)
    print("principal values", w, "\naxes (columns)\n", V)
    emin, emid, emax = V[:, 0], V[:, 1], V[:, 2]
    Jmag = 0.004
    print("predicted instability rate about the middle axis: %.5f per period (|J| = %.3g)" % (Jmag*np.sqrt((w[2]-w[1])*(w[1]-w[0])), Jmag))
    def unit(v): return v/np.linalg.norm(v)
    out = {}
    out['max'] = run(unit(emax + 0.15*emid + 0.10*emin), Jmag, 120, x0, T, BB, "near the axis of largest value (short in-plane axis)")
    out['min'] = run(unit(emin + 0.15*emid + 0.10*emax), Jmag, 120, x0, T, BB, "near the axis of smallest value (normal to the plane)")
    out['mid'] = run(unit(emid + 0.03*emax + 0.02*emin), Jmag, 360, x0, T, BB, "near the MIDDLE axis (long axis of the eight)")
    js, pj = out['mid']
    c = js @ emid / Jmag
    print("\nmiddle-axis run: component of j along the middle axis, every 20 periods:\n", c[::20])
    np.save('/tmp/hw/tennis_mid.npy', js)
