"""
skeptic_T027_toy.py -- SKEPTIC: an independent test of Steps 4-8 of the HERETIC's tumbling theorem (T025) on a
system that is NOT the three-body problem.

The HERETIC states that (b), (c), (e) hold for any Hamiltonian flow with a free SO(3) symmetry and a periodic
point with J = 0 at which the multiplier 1 has algebraic multiplicity exactly 8.  Here is such a system, chosen
to be as unfriendly as possible:

    phase space T*(SO(3) x R^2), left-invariant;  reduced variables (mu in R^3 body momentum, s in R^2, p in R^2)
    H = 1/2 mu.A(s) mu + 1/2 sum_k (p_k - n_k(s).mu)^2 + V(s)
    mu' = mu x Omega,  Omega = dH/dmu = A mu - sum_k (p_k - n_k.mu) n_k,   g' = g hat(Omega),   J = g mu conserved.

A(s): symmetric, s-dependent, values do not commute.  n_k(s): a NON-ABELIAN gauge field with curvature (so the
phase h depends on the shape at order one off the orbit: the block C of Step 8 is O(1)), linear in the momentum
(so the shape is forced at FIRST order in mu: u*(mu) = O(mu), unlike the three-body problem where a reflection
kills it).  V even in s_2, so s_2 = 0 carries a periodic orbit with mu = 0; its path in shape space is a retraced
segment, so its holonomy is 1 whatever n is: (H0) holds.  P_red is the 2x2 transverse Hill map.

Tested, at fixed energy E0:
  (a)  the tensor from the monodromy: (M-1) Y_b = sum_a B_ab X_a, dJ(Y_b) = e_b, dH(Y_b) = 0; symmetric? period shift 0?
  (c)  relative periodic orbits with |mu| = eps: Newton from random directions on the sphere; how many, and where?
  (d)  rotation angle theta = b_i eps + O(eps^2), about J
  (e)  the tumbling pair of the reduced return map: middle axis real, ln(lam)/eps -> sqrt((bmax-bmid)(bmid-bmin));
       extreme axes |lam| = 1, phase/eps -> sqrt((b_i-b_j)(b_i-b_k)); the other pair -> multipliers of P_red.
Nothing from the HERETIC's or anyone's code is imported.
"""
import numpy as np, sys
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

rng = np.random.default_rng(20261211)
def sym(M): return (M + M.T) / 2
A0 = np.diag([1.0, 1.9, 0.6]) + 0.15 * sym(rng.standard_normal((3, 3)))
A1 = 0.35 * sym(rng.standard_normal((3, 3)))
A2 = 0.35 * sym(rng.standard_normal((3, 3)))
A3 = 0.30 * sym(rng.standard_normal((3, 3)))
NC = 0.45 * rng.standard_normal((2, 3, 3))      # n_k(s) = NC[k,0] + s1 NC[k,1] + s2 NC[k,2]
NU = 1.7

def Amat(s): return A0 + s[0] * A1 + s[1] * A2 + s[0] ** 2 * A3
def dAmat(s): return (A1 + 2 * s[0] * A3, A2)
def nvec(s): return NC[:, 0] + s[0] * NC[:, 1] + s[1] * NC[:, 2]          # (2,3)
def V(s): return 0.5 * s[0] ** 2 + 0.25 * s[0] ** 4 + 0.5 * NU ** 2 * s[1] ** 2 * (1 + 0.5 * s[0] ** 2) + 0.1 * s[1] ** 4
def dV(s): return np.array([s[0] + s[0] ** 3 + 0.5 * NU ** 2 * s[1] ** 2 * s[0],
                            NU ** 2 * s[1] * (1 + 0.5 * s[0] ** 2) + 0.4 * s[1] ** 3])
def Ham(y):
    mu, s, p = y[0:3], y[3:5], y[5:7]
    w = p - nvec(s) @ mu
    return 0.5 * mu @ Amat(s) @ mu + 0.5 * w @ w + V(s)

def rhs(t, y):
    mu, s, p, q = y[0:3], y[3:5], y[5:7], y[7:11]
    A = Amat(s); n = nvec(s); dA = dAmat(s)
    w = p - n @ mu
    Om = A @ mu - n.T @ w
    dmu = np.cross(mu, Om)
    dvv = dV(s)
    dp = np.empty(2)
    for k in range(2):
        # d n_l / d s_k = NC[l, 1+k]
        dp[k] = -0.5 * mu @ dA[k] @ mu + sum(w[l] * (NC[l, 1 + k] @ mu) for l in range(2)) - dvv[k]
    dq = 0.5 * np.array([-q[1] * Om[0] - q[2] * Om[1] - q[3] * Om[2],
                         q[0] * Om[0] + q[2] * Om[2] - q[3] * Om[1],
                         q[0] * Om[1] + q[3] * Om[0] - q[1] * Om[2],
                         q[0] * Om[2] + q[1] * Om[1] - q[2] * Om[0]])
    return np.concatenate([dmu, w, dp, dq])

def flow(x, tau, rot=False):
    y0 = np.concatenate([x, [1.0, 0, 0, 0]])
    sol = solve_ivp(rhs, (0, tau), y0, method='DOP853', rtol=1e-12, atol=1e-13)
    y = sol.y[:, -1]
    if not rot:
        return y[:7]
    q = y[7:11] / np.linalg.norm(y[7:11])
    vn = np.linalg.norm(q[1:])
    rho = 2 * np.arctan2(vn, q[0]) * q[1:] / vn if vn > 1e-300 else np.zeros(3)
    return y[:7], rho

out = open(__file__.replace('.py', '.out'), 'w')
def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); out.write(s + '\n'); out.flush()

# ------------------------------------------------------------------ the J = 0 orbit
p10 = 1.2
z0 = np.array([0, 0, 0, 0.0, 0.0, p10, 0.0])
E0 = Ham(z0)
# period: s1 returns to 0 with p1 > 0
ev = lambda t, y: y[3]; ev.direction = 1
sol = solve_ivp(rhs, (0, 50), np.concatenate([z0, [1, 0, 0, 0]]), method='DOP853', rtol=1e-13, atol=1e-14, events=ev, dense_output=True)
T = [t for t in sol.t_events[0] if t > 1e-6][0]
zT, rhoT = flow(z0, T, rot=True)
log("J=0 orbit: E0 = %.12f, T = %.12f, closure |z(T)-z0| = %.2e, holonomy |rho(T)| = %.2e   (H0)" % (E0, T, np.linalg.norm(zT - z0), np.linalg.norm(rhoT)))
# how far does the body frame turn on the way (non-trivial gauge)?
solm = solve_ivp(rhs, (0, T / 4), np.concatenate([z0, [1, 0, 0, 0]]), method='DOP853', rtol=1e-12, atol=1e-13)
qm = solm.y[7:11, -1]
log("   body frame at T/4 is turned by %.4f rad (the connection is not trivial along the orbit)" % (2 * np.arccos(min(1, abs(qm[0])))))

# ------------------------------------------------------------------ (a) the tensor from the monodromy (finite differences)
def lin(x0, tau, d=2e-6):
    cols_z, cols_r = [], []
    for i in range(7):
        e = np.zeros(7); e[i] = d
        a, ra = flow(x0 + e, tau, rot=True); b, rb = flow(x0 - e, tau, rot=True)
        cols_z.append((a - b) / (2 * d)); cols_r.append((ra - rb) / (2 * d))
    return np.array(cols_z).T, np.array(cols_r).T
DZ, DR = lin(z0, T)
log("(a) d mu(T)/d mu(0) - 1: max %.2e (body momentum returns: holonomy 1)" % np.abs(DZ[0:3, 0:3] - np.eye(3)).max())
P = DZ[3:7, 3:7]; K = DZ[3:7, 0:3]; N = DR[:, 0:3]; Q = DR[:, 3:7]
f = rhs(0, np.concatenate([z0, [1, 0, 0, 0]]))[3:7]
dHs = np.concatenate([dV(z0[3:5]), z0[5:7]])
pn = z0[5:7] @ nvec(z0[3:5])                                   # dH has the mu-component -p.n
# P_red: quotient of ker dH_shape by the flow
Wb = np.linalg.svd(np.vstack([dHs, f]))[2][2:].T             # orthonormal basis of {dH, f}^perp  (4x2)
Pred = Wb.T @ P @ Wb
log("    P_red (2x2): trace %.8f, det %.8f, det(P_red-1) = %.6f   (H1: not 0)" % (np.trace(Pred), np.linalg.det(Pred), np.linalg.det(Pred - np.eye(2))))
Bt = np.zeros((3, 3)); cshift = np.zeros(3); res = np.zeros(3)
for b in range(3):
    eb = np.eye(3)[b]
    # unknowns (u in R^4, c): (P-1)u - c f = -K e_b ; dH_shape u = (p.n) e_b ; f.u = 0
    Ms = np.zeros((6, 5)); r = np.zeros(6)
    Ms[0:4, 0:4] = P - np.eye(4); Ms[0:4, 4] = -f; r[0:4] = -K @ eb
    Ms[4, 0:4] = dHs; r[4] = pn @ eb
    Ms[5, 0:4] = f; r[5] = 0
    solb, resid, rk, sv = np.linalg.lstsq(Ms, r, rcond=None)
    res[b] = np.linalg.norm(Ms @ solb - r)
    Bt[:, b] = N @ eb + Q @ solb[0:4]; cshift[b] = solb[4]
log("    tumbling tensor B (rotation vector per unit momentum, from the monodromy):")
for i in range(3): log("       " + "  ".join("%+.8f" % v for v in Bt[i]))
log("    asymmetry max|B - B^T| = %.2e ; period shifts c_b = %s ; residual of the overdetermined solve %.1e"
    % (np.abs(Bt - Bt.T).max(), np.array2string(cshift, precision=2), res.max()))
log("    slaved shape response |u_b| = %s (first order in mu: not zero here)" % np.array2string(np.linalg.norm(np.array([np.linalg.lstsq(np.vstack([np.hstack([P - np.eye(4), -f[:, None]]), np.hstack([dHs, 0]), np.hstack([f, 0])]), np.concatenate([-K[:, b], [pn[b], 0]]), rcond=None)[0][:4] for b in range(3)]), axis=1), precision=4))
Bs = sym(Bt)
bval, bvec = np.linalg.eigh(Bs)
log("    principal values b = %s   (H2: distinct)" % np.array2string(bval, precision=8))
log("    naive guess int_0^T A dt (ignores gauge and slaving) has eigenvalues %s" % np.array2string(np.linalg.eigvalsh(sum(Amat(sol.sol(t)[3:5]) for t in np.linspace(0, T, 2001)[:-1]) * T / 2000), precision=5))

# ------------------------------------------------------------------ (c) relative periodic orbits at |mu| = eps
def solve_rpo(eps, m0, x_shape=None, tau0=None):
    """unknowns: m (3), s2, p1, p2, tau ; start on the section s1 = 0."""
    m0 = m0 / np.linalg.norm(m0)
    t1 = np.cross(m0, [1, 0, 0]) if abs(m0[0]) < 0.9 else np.cross(m0, [0, 1, 0]); t1 /= np.linalg.norm(t1); t2 = np.cross(m0, t1)
    def F(u):
        m = u[0:3]; x = np.concatenate([eps * m, [0.0, u[3], u[4], u[5]]])
        y = flow(x, u[6])
        dm = (y[0:3] - x[0:3]) / eps ** 2
        return np.array([dm @ t1, dm @ t2, m @ m - 1, y[3] / eps, (y[4] - x[4]) / eps, (y[6] - x[6]) / eps, (Ham(x) - E0) / eps])
    u0 = np.concatenate([m0, [0, p10, 0, T] if x_shape is None else x_shape])
    if tau0 is not None: u0[6] = tau0
    r = least_squares(F, u0, method='lm', xtol=1e-14, ftol=1e-14, gtol=1e-14, diff_step=1e-7)
    return r.x, np.abs(F(r.x)).max()

eps = 0.02
found = []
nstart = int(sys.argv[1]) if len(sys.argv) > 1 else 36
nconv = 0
for k in range(nstart):
    m0 = rng.standard_normal(3)
    u, resid = solve_rpo(eps, m0)
    if resid < 1e-7 and abs(u[6] - T) < 0.5:
        nconv += 1
        if not any(np.linalg.norm(u[0:3] - w[0:3]) < 1e-5 for w in found):
            found.append(u)
log("(c) eps = %.3f: %d random starting directions, %d converged, DISTINCT relative periodic orbits found: %d" % (eps, nstart, nconv, len(found)))
axes = []
for u in found:
    ov = bvec.T @ u[0:3]
    i = int(np.argmax(np.abs(ov)))
    axes.append((i, np.sign(ov[i])))
    log("     direction of mu in the principal frame of B: (%+.5f, %+.5f, %+.5f)  -> axis %d, sign %+d ; tau - T = %+.3e ; |s2|,|p2| = %.2e %.2e"
        % (ov[0], ov[1], ov[2], i, int(np.sign(ov[i])), u[6] - T, abs(u[3]), abs(u[5])))
log("     set of (axis, sign) found: %s" % sorted(set(axes)))

# ------------------------------------------------------------------ (d), (e) along the three families
def reduced_multipliers(x, tau, d=2e-6):
    DF = np.zeros((7, 7))
    for i in range(7):
        e = np.zeros(7); e[i] = d
        DF[:, i] = (flow(x + e, tau) - flow(x - e, tau)) / (2 * d)
    gH = np.zeros(7)
    for i in range(7):
        e = np.zeros(7); e[i] = 1e-6
        gH[i] = (Ham(x + e) - Ham(x - e)) / 2e-6
    gC = np.concatenate([x[0:3], np.zeros(4)])
    fl = rhs(0, np.concatenate([x, [1, 0, 0, 0]]))[:7]
    W = np.linalg.svd(np.vstack([gH, gC, fl]))[2][3:].T        # orthonormal basis of {dH, dC, flow}^perp (7x4)
    return np.linalg.eigvals(W.T @ DF @ W)

order = np.argsort(bval)
names = {order[0]: 'min', order[1]: 'MIDDLE', order[2]: 'max'}
pred_red = np.linalg.eigvals(Pred)
log("(d),(e)  multipliers of P_red: %s   (modulus %s)" % (np.array2string(pred_red, precision=6), np.array2string(np.abs(pred_red), precision=6)))
for i in range(3):
    j, k = [a for a in range(3) if a != i]
    dE = (bval[i] - bval[j]) * (bval[i] - bval[k])
    log("  family about axis %d (b = %+.6f, %s): det E = (b_i-b_j)(b_i-b_k) = %+.6f -> predicted %s, |exponent|/eps -> %.6f"
        % (i, bval[i], names[i], dE, "REAL pair (unstable)" if dE < 0 else "pair on the unit circle", np.sqrt(abs(dE))))
    u = None
    for e in (0.04, 0.02, 0.01, 0.005):
        if u is None:
            u, resid = solve_rpo(e, bvec[:, i])
        else:
            u, resid = solve_rpo(e, u[0:3], x_shape=list(u[3:6]) + [u[6]])
        x = np.concatenate([e * u[0:3], [0.0, u[3], u[4], u[5]]])
        y, rho = flow(x, u[6], rot=True)
        jh = u[0:3] / np.linalg.norm(u[0:3])
        theta = rho @ jh
        perp = np.linalg.norm(rho - theta * jh)
        lam = reduced_multipliers(x, u[6])
        near = sorted(lam, key=lambda z: abs(z - 1))
        tp = near[:2]; other = near[2:]
        if abs(tp[0].imag) < 1e-9:
            desc = "real: ln(lam)/eps = %+.6f, %+.6f" % tuple(sorted(np.log(np.abs(np.real(tp))) / e))
        else:
            desc = "complex: |lam| - 1 = %+.1e, phase/eps = %.6f" % (abs(tp[0]) - 1, abs(np.angle(tp[0])) / e)
        log("     eps = %.3f: resid %.1e | theta/eps = %+.6f (b_i = %+.6f), rotation off the J axis %.1e | tumbling pair %s | other pair: modulus %.6f, angle %.6f"
            % (e, resid, theta / e, bval[i], perp, desc, abs(other[0]), abs(np.angle(other[0]))))
log("done")
