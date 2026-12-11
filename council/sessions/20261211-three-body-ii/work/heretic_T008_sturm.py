"""HERETIC opening: the Sturm law for syzygies at L=0 (equal masses).
Checks on Li-Liao equal-mass orbits (x1=-1,x2=1,x3=0; v1=v2=(a,b), v3=-2(a,b)):
 (S0) w3-equation  d/dt( w3dot/(4I) ) = -q w3,  q = K/I^2 + (1/(2I)) sum r^-3
      v-equation   d/dt( I vdot )     = -P v,   P = 8K - Idot^2/I + 2I sum r^-3 - 2U >= 0
 (S1) one-hump: between consecutive syzygies vdot changes sign exactly once
 (S2) n_raw vs WKB (1/pi) oint sqrt(4K/I + 2 sum r^-3) dt
      upper (Lyapunov):  n_raw^2 < oint I dt * oint q dt *4/4 -> n_raw < sqrt(oint 4I dt * oint q dt)/2
      lower (Pruefer):   n_raw*pi >= sqrt6 oint I^-3/4 dt - (7/8) TV(ln I)
 (S3) area virial: oint w3dot^2/(4I) dt = oint q w3^2 dt
"""
import sys, csv, numpy as np
from scipy.integrate import solve_ivp
from multiprocessing import Pool

def rhs(t, y):
    q = y[:6].reshape(3, 2); a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j] - q[i]; a[i] += d / np.dot(d, d) ** 1.5
    return np.concatenate([y[6:], a.ravel()])

def quantities(Y):
    q = Y[:6].T.reshape(-1, 3, 2); p = Y[6:].T.reshape(-1, 3, 2)
    d = [q[:, 1] - q[:, 0], q[:, 2] - q[:, 0], q[:, 2] - q[:, 1]]
    dv = [p[:, 1] - p[:, 0], p[:, 2] - p[:, 0], p[:, 2] - p[:, 1]]
    r = [np.linalg.norm(x, axis=1) for x in d]
    I = sum(x ** 2 for x in r) / 3
    Id = sum(2 * np.einsum('ij,ij->i', x, y) for x, y in zip(d, dv)) / 3
    K = 0.5 * np.einsum('ijk,ijk->i', p, p)
    U = sum(1 / x for x in r); S3 = sum(x ** -3 for x in r)
    k = [x ** -3 for x in r]; P2 = k[0] * k[1] + k[0] * k[2] + k[1] * k[2]
    cr = lambda a, b: a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]
    w3 = (2 / np.sqrt(3)) * cr(d[0], d[1])
    w3d = (2 / np.sqrt(3)) * (cr(dv[0], d[1]) + cr(d[0], dv[1]))
    # accelerations (equal unit masses) -> analytic w3'' and I''
    acc = np.zeros_like(q)
    pr = [(0, 1, 0), (0, 2, 1), (1, 2, 2)]
    for i, j, k in pr:
        f = d[k] / r[k][:, None] ** 3
        acc[:, i] += f; acc[:, j] -= f
    da = [acc[:, 1] - acc[:, 0], acc[:, 2] - acc[:, 0], acc[:, 2] - acc[:, 1]]
    w3dd = (2 / np.sqrt(3)) * (cr(da[0], d[1]) + 2 * cr(dv[0], dv[1]) + cr(d[0], da[1]))
    Idd = sum(2 * np.einsum('ij,ij->i', x, x) + 2 * np.einsum('ij,ij->i', y, z) for x, y, z in zip(dv, d, da)) / 3
    return dict(I=I, Id=Id, K=K, U=U, S3=S3, w3=w3, w3d=w3d, w3dd=w3dd, Idd=Idd, P2=P2)

def one(row):
    cls, n, a, b, T = row['cls'], row['n'], float(row['v1']), float(row['v2']), float(row['T'])
    y0 = np.array([-1, 0, 1, 0, 0, 0, a, b, a, b, -2 * a, -2 * b], float)
    sol = solve_ivp(rhs, [0, T], y0, method='DOP853', rtol=1e-12, atol=1e-12, dense_output=True)
    # adaptive grid: each integrator step cut in 6 (resolves close encounters)
    tt = sol.t; t = np.unique(np.concatenate([tt[:-1] + (tt[1:] - tt[:-1]) * k / 6 for k in range(6)] + [[T]]))
    Q = quantities(sol.sol(t)); I, K, U, S3, w3, w3d, Id = (Q[k] for k in ('I', 'K', 'U', 'S3', 'w3', 'w3d', 'Id'))
    E = np.mean(K - U); q = K / I ** 2 + S3 / (2 * I)
    integ = lambda f: np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(t))
    # S0: pointwise identities with ANALYTIC derivatives (no finite differences)
    res_w = Q['w3dd'] / (4 * I) - w3d * Id / (4 * I ** 2) + q * w3
    P = 8 * K - Id ** 2 / I + 2 * I * S3 - 2 * U
    Ivd = w3d - w3 * Id / I                                   # I * d/dt(w3/I)
    res_v = Q['w3dd'] - w3d * Id / I - w3 * Q['Idd'] / I + w3 * Id ** 2 / I ** 2 + P * w3 / I
    relw = np.max(np.abs(res_w) / (np.abs(q * w3) + np.abs(Q['w3dd'] / (4 * I)) + 1e-300))
    relv = np.max(np.abs(res_v) / (np.abs(P * w3 / I) + np.abs(Q['w3dd']) + 1e-300))
    s_ = np.sign(w3[1:-1]); zc = np.nonzero(s_[1:] != s_[:-1])[0] + 1   # interior sign changes; t=0 is itself a syzygy
    n_raw = len(zc) + 1
    sv = np.sign(Ivd); bounds = [0] + list(zc + 1) + [len(t) - 1]
    humps_ok = all(np.count_nonzero(np.diff(sv[bounds[k] + 1:bounds[k + 1]]) != 0) == 1 for k in range(len(bounds) - 1))
    wkb = integ(np.sqrt(4 * K / I + 2 * S3)) / np.pi
    weyl = integ(np.sqrt(2 * S3 + 2 * np.sqrt(3 * Q['P2']))) / np.pi   # (1/pi) oint tr sqrt(A), A = tidal Laplacian
    upper = 0.5 * np.sqrt(integ(4 * I) * integ(q))
    TV = np.sum(np.abs(np.diff(np.log(I))))
    lower = (np.sqrt(6) * integ(I ** -0.75) - 0.875 * TV) / np.pi
    vir = integ(w3d ** 2 / (4 * I)) / integ(q * w3 ** 2)
    Ts = T * abs(E) ** 1.5
    return (cls, n, T, Ts, n_raw, wkb, weyl, lower, upper, relw, relv,
            P.min(), humps_ok, vir)

if __name__ == '__main__':
    rows = list(csv.DictReader(open('council/sessions/20261210-three-body/work/data/liao2017_equal_mass.csv')))
    Tmax = float(sys.argv[1]) if len(sys.argv) > 1 else 60
    rows = [r for r in rows if float(r['T']) <= Tmax]
    with Pool(3) as pool:
        out = pool.map(one, rows, chunksize=2)
    print("cls n T T* n_raw WKB Weyl lower upper res_w res_v Pmin onehump areavirial")
    for o in out:
        print("%s %s %.3f %.3f %d %.3f %.3f %.3f %.3f %.1e %.1e %.3e %s %.8f" % o)
    A = np.array([[o[4], o[5], o[7], o[8], o[3]] for o in out]); Wy = np.array([o[6] for o in out])
    print("\n# orbits:", len(out))
    print("max residual w-eq %.2e, v-eq %.2e" % (max(o[9] for o in out), max(o[10] for o in out)))
    print("min P over all orbits: %.3e ; one-hump law holds on all: %s" % (min(o[11] for o in out), all(o[12] for o in out)))
    print("area virial ratio range: %.8f .. %.8f" % (min(o[13] for o in out), max(o[13] for o in out)))
    print("WKB/n_raw: min %.4f median %.4f max %.4f" % (np.min(A[:, 1] / A[:, 0]), np.median(A[:, 1] / A[:, 0]), np.max(A[:, 1] / A[:, 0])))
    print("Weyl/n_raw: min %.4f median %.4f max %.4f" % (np.min(Wy / A[:, 0]), np.median(Wy / A[:, 0]), np.max(Wy / A[:, 0])))
    print("lower<=n_raw on all: %s ; n_raw<upper on all: %s" % (np.all(A[:, 2] <= A[:, 0]), np.all(A[:, 0] < A[:, 3])))
    print("upper/n_raw: min %.3f median %.3f max %.3f" % (np.min(A[:, 3] / A[:, 0]), np.median(A[:, 3] / A[:, 0]), np.max(A[:, 3] / A[:, 0])))
    print("lower/n_raw: min %.3f median %.3f max %.3f" % (np.min(A[:, 2] / A[:, 0]), np.median(A[:, 2] / A[:, 0]), np.max(A[:, 2] / A[:, 0])))
    print("T*/n_raw: min %.4f max %.4f" % (np.min(A[:, 4] / A[:, 0]), np.max(A[:, 4] / A[:, 0])))
