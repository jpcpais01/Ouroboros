# INTUITIONIST T033: Moore's eight vs Simo's eight in one free homotopy class.
#  (1) refine both in the Euler ansatz (half-period reversor shooting), (2) symmetry group of each, computed on the
#  shape curve zeta(t) in the T021 chart (collisions inf,-1,+1; Lagrange +-i sqrt3), (3) Floquet multipliers,
#  (4) continuation in the force exponent alpha (U = sum r^-alpha), alpha=1 Newton -> alpha=2 strong force.
# usage: python3 intuitionist_T033_eights.py [part]
import numpy as np, sys, itertools
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
I, J = np.array([0, 0, 1]), np.array([1, 2, 2])
def make_rhs(al):
    def rhs(t, y):
        q = y[:6].reshape(3, 2); d = q[J] - q[I]
        r2 = d[:, 0]**2 + d[:, 1]**2
        f = al * d / r2[:, None]**(1 + al/2)
        a = np.empty((3, 2)); a[0] = f[0] + f[1]; a[1] = -f[0] + f[2]; a[2] = -f[1] - f[2]
        return np.concatenate([y[6:], a.ravel()])
    return rhs
def jac(y, al):
    # 12x12 Jacobian of the vector field
    q = y[:6].reshape(3, 2); A = np.zeros((6, 6))
    for (i, j) in [(0, 1), (0, 2), (1, 2)]:
        d = q[j] - q[i]; r2 = d @ d
        # force on i: al d / r^(al+2); derivative wrt d
        Mx = al * (np.eye(2) / r2**(1 + al/2) - (al + 2) * np.outer(d, d) / r2**(2 + al/2))
        for (a, sa) in [(i, 1), (j, -1)]:
            for (b, sb) in [(j, 1), (i, -1)]:
                A[2*a:2*a+2, 2*b:2*b+2] += sa * sb * Mx
    Jm = np.zeros((12, 12)); Jm[:6, 6:] = np.eye(6); Jm[6:, :6] = A
    return Jm
def y0f(vx, vy): return np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float)
def energy(vx, vy, al): return 3*(vx*vx + vy*vy) - (2 + 2.0**-al)
def tstar(vx, vy, T, al): return T * abs(energy(vx, vy, al))**((2 + al)/(2*al))
TOL = 1e-12
def half_res(p, al):
    vx, vy, T = p
    y = solve_ivp(make_rhs(al), (0, T/2), y0f(vx, vy), method='DOP853', rtol=TOL, atol=TOL).y[:, -1]
    q = y[:6].reshape(3, 2); v = y[6:].reshape(3, 2)
    return np.concatenate([q[2], q[0] + q[1], v[0] - v[1]])
def refine(p, al, it=12, verbose=False):
    p = np.array(p, float)
    for k in range(it):
        r = half_res(p, al); Jc = np.empty((6, 3))
        for c in range(3):
            h = 1e-7 * max(1, abs(p[c])); pp = p.copy(); pp[c] += h
            Jc[:, c] = (half_res(pp, al) - r) / h
        d = np.linalg.lstsq(Jc, -r, rcond=None)[0]
        # damp
        s = min(1, 0.02 / max(np.abs(d[:2]).max(), 1e-300)); p += s * d
        if verbose: print(k, np.linalg.norm(r), np.linalg.norm(d))
        if np.linalg.norm(d) < 1e-13: break
    sv = np.linalg.svd(Jc, compute_uv=False)
    return p, np.linalg.norm(half_res(p, al)), sv
def orbit(p, al, n=6001):
    vx, vy, T = p
    sol = solve_ivp(make_rhs(al), (0, T), y0f(vx, vy), method='DOP853', rtol=TOL, atol=TOL, dense_output=True)
    return sol
def zeta_of(y):
    q = y[:6].reshape(3, 2, -1) if y.ndim == 2 else y[:6].reshape(3, 2)
    z = q[:, 0] + 1j*q[:, 1]
    xi1 = (z[1] - z[0]) / np.sqrt(2); xi2 = (z[2] - (z[0] + z[1])/2) * np.sqrt(2/3)
    return np.sqrt(3) * xi2 / xi1
def mob_from(pts):
    # Moebius map sending (inf,-1,1) -> pts (each in C or inf); return as function on C (with inf as np.inf)
    a, b, c = pts
    # standard: f(z) maps (inf,-1,1) -> (a,b,c). Build via cross ratios numerically: use matrix form.
    def mat(p0, p1, p2):
        # matrix sending (p0,p1,p2)->(inf,0,1)?? simpler: map z->(z-p1)(p2-p0)/((z-p0)(p2-p1)) sends p1->0,p2->1,p0->inf
        def M(p): return p
        if p0 == np.inf: return np.array([[1, -p1], [0, p2 - p1]], complex)
        if p1 == np.inf: return np.array([[0, p2 - p0], [1, -p0]], complex)  # z -> (p2-p0)/(z-p0)
        if p2 == np.inf: return np.array([[1, -p1], [1, -p0]], complex)
        return np.array([[p2 - p0, -p1*(p2 - p0)], [p2 - p1, -p0*(p2 - p1)]], complex)
    A = mat(np.inf, -1.0, 1.0); B = mat(a, b, c)
    return np.linalg.inv(B) @ A
def apply(Mm, z, conj):
    if conj: z = np.conj(z)
    return (Mm[0, 0]*z + Mm[0, 1]) / (Mm[1, 0]*z + Mm[1, 1])
def chord(z, w):
    return 2*np.abs(z - w) / np.sqrt((1 + np.abs(z)**2) * (1 + np.abs(w)**2))
PTS = {0: np.inf, 1: -1.0, 2: 1.0}  # collision 12 at inf, 13 at -1, 23 at +1 ; label pts by the body NOT in collision
def group():
    els = []
    for perm in itertools.permutations(range(3)):
        Mm = mob_from(tuple(PTS[perm[k]] for k in range(3)))
        for conj in (False, True):
            els.append((perm, conj, Mm))
    return els
def symmetries(sol, T, tolsym=1e-6):
    ts = np.linspace(0, T, 4001)[:-1]; Z = zeta_of(sol.sol(ts))
    out = []
    for perm, conj, Mm in group():
        GZ = apply(Mm, Z, conj)
        for eps in (1, -1):
            # coarse search of shift c: g zeta(t) = zeta(eps t + c)
            best = (9, 0)
            for c in np.linspace(0, T, 1201)[:-1]:
                W = zeta_of(sol.sol(np.mod(eps*ts[::20] + c, T)))
                e = np.max(chord(GZ[::20], W))
                if e < best[0]: best = (e, c)
            f = lambda c: np.max(chord(GZ, zeta_of(sol.sol(np.mod(eps*ts + c, T)))))
            r = minimize_scalar(f, bounds=(best[1] - T/600, best[1] + T/600), method='bounded', options={'xatol': 1e-13})
            out.append((perm, conj, eps, r.x % T / T, r.fun))
    return out
def monodromy(p, al):
    vx, vy, T = p; rhs = make_rhs(al)
    def big(t, Y):
        y = Y[:12]; Phi = Y[12:].reshape(12, 12)
        return np.concatenate([rhs(t, y), (jac(y, al) @ Phi).ravel()])
    Y0 = np.concatenate([y0f(vx, vy), np.eye(12).ravel()])
    Y = solve_ivp(big, (0, T), Y0, method='DOP853', rtol=1e-12, atol=1e-12).y[:, -1]
    return Y[12:].reshape(12, 12)
if __name__ == '__main__':
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'
    cat = {'Moore': (0.34711688811892693824277692032030, 0.53272494538803022926202798769192, 6.3259139829262116775890003339670),
           'Simo': (0.33940741199085883468548161042010, 0.53618497815142346876810993805298, 6.2908187650759827242834273725023)}
    P = {}
    for name, p in cat.items():
        p2, res, sv = refine(p, 1.0)
        P[name] = p2
        print(f"{name}: refined (vx,vy,T)=({p2[0]:.15f},{p2[1]:.15f},{p2[2]:.13f}) half-res {res:.1e} "
              f"E={energy(p2[0], p2[1], 1):.12f} T*={tstar(*p2, 1):.12f}  sing.vals {sv}")
    print("T*_Simo/T*_Moore - 1 = %.4e" % (tstar(*P['Simo'], 1) / tstar(*P['Moore'], 1) - 1))
    if part in ('all', 'sym'):
        for name in P:
            sol = orbit(P[name], 1.0)
            S = symmetries(sol, P[name][2])
            good = [s for s in S if s[4] < 1e-6]
            print(f"\n{name}: |Sym| = {len(good)} of 24 (threshold 1e-6 chordal); residuals of the symmetric ones max "
                  f"{max(s[4] for s in good):.1e}; smallest non-symmetric residual {min(s[4] for s in S if s[4] >= 1e-6):.2e}")
            for s in sorted(S, key=lambda s: s[4]):
                print(f"   perm={s[0]} mirror={int(s[1])} eps={s[2]:+d} shift/T={s[3]:.6f} residual={s[4]:.2e}")
    if part in ('all', 'floq'):
        for name in P:
            M = monodromy(P[name], 1.0)
            ev = np.linalg.eigvals(M)
            ev = ev[np.argsort(-np.abs(ev))]
            print(f"\n{name}: Floquet multipliers (|.|, arg/pi):")
            for e in ev: print(f"   {e.real:+.8f}{e.imag:+.8f}i   |{abs(e):.8f}|  arg/pi={np.angle(e)/np.pi:+.6f}")
