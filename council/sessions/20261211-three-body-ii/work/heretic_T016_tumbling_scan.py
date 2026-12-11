r"""HERETIC T016: the tumbling tensor B and the vertical index law on the Li-Liao 2017 equal-mass catalogue.

For a planar L=0 periodic orbit (unit masses), out-of-plane variations satisfy  z_i'' = sum_j (z_j - z_i)/r_ij^3.
With X(t) = [x(t) y(t)] (3x2: the bodies' x- and y-coordinates, centre of mass at 0) every centre-of-mass-free
vertical displacement is a tilt  z = X c,  and solutions are  G c' = Jc (constant),  G = X^T X  (planar inertia tensor).
Tilt tensor:  c(t0+T) - c(t0) = B Jc,   B = f.p. \oint G^{-1} dt   (Hadamard finite part at the syzygies).

Claims tested here, orbit by orbit:
  (1) B is symmetric, and  M_vert = 1 + N, N^2 = 0.
  (2) i_vert := #conjugate points of t0 in (t0,t0+T)  (= vertical Morse index, periodic problem)  =  n_raw - neg(B).
Output: one line per orbit;  summary of signatures.
usage: python3 heretic_T016_tumbling_scan.py [Tmax [stride offset]]   (parallel slices; merge the outputs)
"""
import csv, sys, numpy as np
from scipy.integrate import solve_ivp
P = np.array([[-1, 1, 0], [-1, -1, 2]], float); P[0] /= np.sqrt(2); P[1] /= np.sqrt(6)   # mass-normalised Jacobi map (unit masses)

def lap(q):
    d01, d02, d12 = q[1]-q[0], q[2]-q[0], q[2]-q[1]
    k01, k02, k12 = (np.dot(x, x)**-1.5 for x in (d01, d02, d12))
    Lp = np.array([[k01+k02, -k01, -k02], [-k01, k01+k12, -k12], [-k02, -k12, k02+k12]])
    a = np.array([k01*d01 + k02*d02, -k01*d01 + k12*d12, -k02*d02 - k12*d12])
    return Lp, a
def rhs(t, Y):
    q = Y[:6].reshape(3, 2); Lp, a = lap(q)
    Z = Y[12:18].reshape(3, 2); Zd = Y[18:24].reshape(3, 2)
    return np.concatenate([Y[6:12], a.ravel(), Zd.ravel(), (-Lp @ Z).ravel()])
def rhs0(t, Y):
    q = Y[:6].reshape(3, 2); Lp, a = lap(q); return np.concatenate([Y[6:12], a.ravel()])
def area(q): return (q[1, 0]-q[0, 0])*(q[2, 1]-q[0, 1]) - (q[1, 1]-q[0, 1])*(q[2, 0]-q[0, 0])

def analyse(a, b, T, t0frac=0.0137, tol=1e-12, nsub=24):
    y0 = np.array([-1, 0, 1, 0, 0, 0, a, b, a, b, -2*a, -2*b], float)
    t0 = t0frac*T
    s0 = solve_ivp(rhs0, [0, t0], y0, method='DOP853', rtol=tol, atol=tol)
    y1 = s0.y[:, -1]; X0 = y1[:6].reshape(3, 2); V0 = y1[6:].reshape(3, 2)
    # initial conditions z(0)=0, z'(0)=columns of X0  ->  Jc = X0^T X0 = G0
    Y0 = np.concatenate([y1, np.zeros(6), X0.ravel()])
    s = solve_ivp(rhs, [0, T], Y0, method='DOP853', rtol=tol, atol=tol, dense_output=True)
    ts = np.concatenate([np.linspace(s.t[i], s.t[i+1], nsub, endpoint=False) for i in range(len(s.t)-1)] + [[T]])
    Ys = s.sol(ts)
    q = Ys[:6].T.reshape(-1, 3, 2)
    D = (q[:, 1, 0]-q[:, 0, 0])*(q[:, 2, 1]-q[:, 0, 1]) - (q[:, 1, 1]-q[:, 0, 1])*(q[:, 2, 0]-q[:, 0, 0])
    Z = Ys[12:18].T.reshape(-1, 3, 2)
    PZ = np.einsum('ab,nbc->nac', P, Z)
    dPZ = PZ[:, 0, 0]*PZ[:, 1, 1] - PZ[:, 0, 1]*PZ[:, 1, 0]
    nraw = int(np.sum(D[1:-1]*D[2:] < 0))                 # skip the start, where everything is fine
    nconj = int(np.sum(dPZ[2:-1]*dPZ[3:] < 0))            # dPZ(0)=0 (double zero at t0), skip first samples
    ZT = Ys[12:18, -1].reshape(3, 2); ZdT = Ys[18:24, -1].reshape(3, 2)
    G0 = X0.T @ X0; Gi = np.linalg.inv(G0)
    B = Gi @ X0.T @ ZT @ Gi
    asym = np.linalg.norm(B-B.T)/np.linalg.norm(B)
    Bs = 0.5*(B+B.T); ev = np.linalg.eigvalsh(Bs)
    close = np.linalg.norm(Ys[:12, -1]-y1)
    # unipotence check: Z(T) should lie in span X0 (done), Z'(T) - Z'(0) = V0 * (B G0)  [tilt of velocities]
    uni = np.linalg.norm(ZdT - X0 - V0 @ (B @ G0))/np.linalg.norm(ZdT)
    E = 0.5*np.sum(V0*V0) - sum(1/np.linalg.norm(X0[i]-X0[j]) for i in range(3) for j in range(i+1, 3))
    return dict(nraw=nraw, nconj=nconj, ev=ev, asym=asym, close=close, uni=uni, E=E, Bs=Bs)

if __name__ == '__main__':
    Tmax = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0
    stride = int(sys.argv[2]) if len(sys.argv) > 2 else 1; off = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    rows = list(csv.DictReader(open('council/sessions/20261210-three-body/work/data/liao2017_equal_mass.csv')))
    print("orbit T | n_raw i_vert neg(B) | law: i_vert == n_raw - neg(B) | eig(B)*|E|^(-1/2) | asym  unipot  closure")
    tally = {}; bad = 0; nn = 0
    for ir, r in enumerate(rows):
        T = float(r['T'])
        if T > Tmax or ir % stride != off: continue
        try:
            o = analyse(float(r['v1']), float(r['v2']), T)
        except Exception as e:
            print(r['cls'], r['n'], 'FAILED', e); continue
        neg = int(np.sum(o['ev'] < 0)); ok = (o['nconj'] == o['nraw'] - neg)
        nn += 1; bad += (not ok); tally[neg] = tally.get(neg, 0) + 1
        sc = abs(o['E'])**-0.5
        print("%s_%s %.3f | %d %d %d | %s | [%.4f %.4f] | %.1e %.1e %.1e" % (r['cls'], r['n'], T, o['nraw'], o['nconj'], neg,
              'OK' if ok else 'MISMATCH', o['ev'][0]*sc, o['ev'][1]*sc, o['asym'], o['uni'], o['close']), flush=True)
    print("orbits: %d ; law violated on %d ; signature tally {neg(B): count} = %s" % (nn, bad, tally))
