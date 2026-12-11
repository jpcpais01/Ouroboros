"""continuation of the spatial families born from a planar L = 0 orbit by rotation about one of its two in-plane principal axes of the
tumbling tensor.  usage: python3 craftsman_T018_spatial_run2.py <lo|hi> <theta_max> <dtheta> <Li-Liao key, e.g. I.B_1>
(lo / hi = the in-plane axis with the smaller / larger b*).  Prints the three predictions of HERETIC (T3) next to the measurements."""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T018_spatial as S
m = np.ones(3); ax = sys.argv[1]; thmax = float(sys.argv[2]); dth = float(sys.argv[3]); dth0 = dth
import csv
key = sys.argv[4]
row = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2017_equal_mass.csv')))}[key]
vx, vy = float(row['v1']), float(row['v2'])
z0 = np.array([-1, 0, 0, 1, 0, 0, 0, 0, 0, vx, vy, 0, vx, vy, 0, -2*vx, -2*vy, 0], float); T0 = float(row['T']); E0 = S.energy(z0, m)
z0, T0, r0, M0 = S.newton(z0, T0, np.array([0., 0, 1]), 0.0, m, E0)            # polish the eight (theta = 0)
# tumbling tensor from the monodromy: (M-1) Y_a = X_{J_a} z0,  C_ab = dJ_b(Y_a) = (B^{-1})_ab ; principal axes = eigenvectors.
# (Suvakov's initial condition has the Euler configuration on the x-axis; the eight's long axis is 14.07 deg away from it.)
C = np.zeros((3, 3))
for a in range(3):
    Ya = np.linalg.lstsq(M0-np.eye(18), S.gen(np.eye(3)[a])@z0, rcond=1e-8)[0]
    for b in range(3): C[a, b] = S.gradJ(z0, m, np.eye(3)[b])@Ya
w, V = np.linalg.eigh(0.5*(C+C.T))
bstar = 1/w/np.sqrt(abs(E0))
print('C asymmetry %.1e; principal b* =' % np.abs(C-C.T).max(), bstar, ' axes (columns):'); print(np.round(V, 6))
# 'long' = in-plane axis with b* = -3.93, 'short' = in-plane axis with b* = +1.46
inpl = sorted([k for k in range(3) if abs(V[2, k]) < 0.5], key=lambda k: bstar[k])
kk = inpl[0] if ax == 'lo' else inpl[1]
n = V[:, kk]; bn = bstar[kk]
others = [bstar[k] for k in range(3) if k != kk]
disc = (bn-others[0])*(bn-others[1])
print('T3 prediction: T* curvature 1/(4b*) = %.6f; tumbling pair: %s with rate %.4f * theta' % (1/(4*bn), 'ELLIPTIC (extreme axis)' if disc > 0 else 'HYPERBOLIC (middle axis)', np.sqrt(abs(disc))/abs(bn)))
bs = np.sort(bstar); 
print('axis', ax, n, 'angle to x (deg)', np.degrees(np.arctan2(n[1], n[0])), ' b* =', bn, ' predicted T* curvature 1/(4b*) =', 1/(4*bn))
Ts8 = T0*abs(E0)**1.5
Q = S.combasis(m)
# tangent of the family at theta = 0:  (M - 1) Y = X_Jn z0
XJ = S.gen(n)@z0
Y = np.linalg.lstsq(M0-np.eye(18), XJ, rcond=1e-8)[0]
print('base orbit: closure %.1e  T*=%.10f  tangent residual %.1e |Y|=%.3f' % (r0, Ts8, np.linalg.norm((M0-np.eye(18))@Y-XJ), np.linalg.norm(Y)), flush=True)
fn = os.path.join(here, f'craftsman_T018_spatial_{key}_{ax}.jsonl'); f = open(fn, 'w')
hist = [(0.0, z0, T0)]
th = 0.0; first = True
while th < thmax-1e-12:
    step = dth if not first else min(dth, 0.02)
    th2 = th+step
    if first: zp = z0+th2*Y; Tp = T0
    else:
        (ta, za, Ta), (tb, zb, Tb) = hist[-2], hist[-1]
        zp = zb+(zb-za)*(th2-tb)/(tb-ta); Tp = Tb+(Tb-Ta)*(th2-tb)/(tb-ta)
    z, tau, res, M = S.newton(zp, Tp, n, th2, m, E0)
    if not (res < 1e-9):
        dth *= 0.5; print('  newton failed at theta=%.4f (res %.1e); halving step to %g' % (th2, res, dth), flush=True)
        if dth < 1e-4: break
        continue
    first = False; th = th2; hist.append((th, z, tau)); dth = min(dth*1.25, dth0)
    ev, rem = S.multipliers(M, n, th, m)
    J = S.angmom(z, m); E = S.energy(z, m)
    q = z[:9].reshape(3, 3); d = sorted(np.linalg.norm(q[i]-q[j]) for i, j in S.PAIRS)
    rec = dict(theta=th, tau=tau, E=E, Ts=tau*abs(E)**1.5, Ls=float(J@n)*abs(E)**0.5, Jperp=float(np.linalg.norm(J-(J@n)*n)), res=res, rem=rem,
               ev=[[e.real, e.imag] for e in ev], z=list(z), dist=d)
    f.write(json.dumps(rec)+'\n'); f.flush()
    lam = np.sort(np.abs(ev))[::-1]
    print('theta=%.4f T*-T8*=%+.8f (/th^2 %+.6f) L*=%+.7f (L*/th %+.6f) res=%.0e max|ev|=%.6f  ln/th=%.4f  angles/th=%s' % (
        th, rec['Ts']-Ts8, (rec['Ts']-Ts8)/th**2, rec['Ls'], rec['Ls']/th, res, lam[0], np.log(lam[0])/th,
        np.round(np.sort(np.abs(np.angle(ev[np.abs(np.abs(ev)-1) < 1e-6])))[::2]/th, 4)), flush=True)
