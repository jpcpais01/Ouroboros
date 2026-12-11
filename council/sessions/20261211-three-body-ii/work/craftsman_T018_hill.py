"""CRAFTSMAN T018: the sign of INTUITIONIST's H (Law K, T015) computed DIRECTLY, without the index and without chi.
On the centre-of-mass-free phase space V (dim 8), K = ker(M-1) = span(X_H, X_J).  (M-1)V = K^omega, so
     beta(u, v) = omega((M-1)u, v)
is a well-defined bilinear form on V/K (dim 6), and the sign of its determinant does not depend on the basis: sign H := sign det beta.
Tests, orbit by orbit:   (i)  sign det beta  =  - eps * sign chi*  * c1        (Law K (i), sign part)
                         (ii) sign det beta  =  (-1)^ind * c2                  (Hill parity)
with universal constants c1, c2 = +-1 (convention).  Also the block identity behind (ii), checked to rounding on the 8x8 matrices:
     det(M - 1 - s Pi)  with M = [[A,B],[C,D]]:   det(M-1) = (-1)^n det B det S,  S = C + (D-1) B^{-1} (1-A)   (n = 4)."""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T018_morse as MO, craftsman_T013_census as CE, craftsman_T018_morse_analysis as AN
m = np.ones(3); P = MO.relbasis(m); PB = np.block([[P, np.zeros((6, 4))], [np.zeros((6, 4)), P]])
Mass = np.diag(np.repeat(m, 2)); Om = PB.T@np.block([[np.zeros((6, 6)), Mass], [-Mass, np.zeros((6, 6))]])@PB
rows = {j[0]: j for cat in ('liao', 'sat') for j in CE.jobs(cat)}
D = [AN.digest(o) for cat in ('liao', 'sat') for o in AN.load(cat)]; D = [d for d in D if d and d['ok']]
rng = np.random.default_rng(5); sel = [d for d in D if d['cat3'] == 'S'] + list(rng.choice([d for d in D if d['cat3'] == 'U' and d['T'] < 120], 120, replace=False))
c1 = []; c2 = []; blk = []
for d in sel:
    key, m3, vx, vy, T, meta = rows[d['key']]; x = CE.ic(vx, vy, m3)
    xe, M, V, quad, info = L3.flowvar(x, m, T, 0.005)
    Mr = PB.T@M@PB
    K = np.stack([PB.T@L3.field(x, m), PB.T@(L3.JB@x)], 1); K, _ = np.linalg.qr(K)
    U = np.linalg.svd(np.eye(8)-K@K.T)[0][:, :6]
    beta = U.T@(Mr-np.eye(8)).T@Om@U
    sv = np.linalg.svd(beta, compute_uv=False); sdet = np.sign(np.linalg.det(beta))
    eps = d['eps']; schi = np.sign(d['chi'])
    c1.append(sdet*(-eps*schi)); c2.append(sdet*(-1)**d['ind'])
    A_, B_, C_, D_ = Mr[:4, :4], Mr[:4, 4:], Mr[4:, :4], Mr[4:, 4:]; S = C_+(D_-np.eye(4))@np.linalg.solve(B_, np.eye(4)-A_)
    # block identity on a shifted matrix (M-1 is singular): compare det(M - 1 + s E) both ways is not needed; test the factorisation itself
    F1 = np.block([[np.eye(4), np.zeros((4, 4))], [(D_-np.eye(4))@np.linalg.inv(B_), np.eye(4)]]); F2 = np.block([[A_-np.eye(4), B_], [S, np.zeros((4, 4))]])
    blk.append(np.abs(F1@F2-(Mr-np.eye(8))).max()/np.abs(Mr).max())
    if d['key'] in ('I.A_1', 'I.B_1', 'I.A_17', 'I.B_11', 'sat28'): print(f"  {d['key']:8s} ind={d['ind']:3d} eps={eps:+d} sign chi={schi:+.0f} sign det beta={sdet:+.0f}  cond(beta)={sv[0]/sv[-1]:.1e}")
c1 = np.array(c1); c2 = np.array(c2)
print(f"{len(sel)} orbits ({sum(d['cat3']=='S' for d in sel)} stable, rest unstable with T < 120):")
print("  c1 = sign det beta / (-eps sign chi*):  +1 on %d, -1 on %d" % (np.sum(c1 > 0), np.sum(c1 < 0)))
print("  c2 = sign det beta / (-1)^ind:          +1 on %d, -1 on %d" % (np.sum(c2 > 0), np.sum(c2 < 0)))
print("  factorisation M-1 = [[1,0],[(D-1)B^-1,1]] [[A-1,B],[S,0]]: max relative residual %.1e" % max(blk))
