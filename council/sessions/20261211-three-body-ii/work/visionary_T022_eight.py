"""
visionary_T022_eight.py -- computer-assisted certificate for Moore's figure-eight (equal masses, Newton).

Stages
  A  Newton iteration (non-rigorous, only to find a good centre x_c).
  B  Krawczyk test for the symmetric boundary value problem on [0, T/12]:
        x0 in Fix(R0) (Euler configuration, body 3 at the midpoint),  phi_{T/12}(x0) in Fix(R1)
        (isosceles configuration, body 1 on the x-axis).  Unknowns (a,b,c,d) = (q1, v1) at t = 0.
     Success  ==>  exactly one zero x* in the box X; by the reversor lemma the orbit through x*
     is a T-periodic choreography with the D6 symmetry of the eight, L = 0, centre of mass at rest.
  C  Rigorous integration of the box X over the FULL period with 8 planar variations (centre of
     mass reduced) and 4 vertical variations: enclosures of the planar monodromy M (8x8) and of
     the vertical monodromy V (4x4) at x*.
  D  Interval linear algebra:
       - the bordered 12x12 matrix A of the relative-periodic-orbit problem is invertible
         (non-degeneracy of the eight; existence of Henon's rotating family by the IFT);
       - chi = d theta / d L  and  chi* = chi / sqrt|E|,  kappa = 1/chi*;
       - the planar stability indices a, b (trace identities);
       - the in-plane tumbling tensor B (2x2) from V, and its eigenvalues.
Everything certified is printed with outward-rounded decimal bounds and written to
visionary_T022_certificate.json.

Usage: python3 visionary_T022_eight.py [n12] [order] [bits] [tag]
"""
import sys, json, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import visionary_T022_rig as R
from flint import arb, arb_mat, fmpq, ctx

n12 = int(sys.argv[1]) if len(sys.argv) > 1 else 32
order = int(sys.argv[2]) if len(sys.argv) > 2 else 40
bits = int(sys.argv[3]) if len(sys.argv) > 3 else 512
tag = sys.argv[4] if len(sys.argv) > 4 else ""
R.setprec(bits)
PM1 = R.PM1

T = fmpq(632591398, 10 ** 8)          # the period, fixed EXACTLY (this fixes the scale)
h = arb(T / (12 * n12))               # ball containing the exact rational step
HERE = os.path.dirname(os.path.abspath(__file__))
t_start = time.time()


def log(*a):
    print(*a, flush=True)


def ic(a, b, c, d):
    """Point of Fix(R0): q2 = -q1, q3 = 0, v1 = v2, v3 = -2 v1."""
    return [a, b, -a, -b, arb(0), arb(0), c, d, c, d, -2 * c, -2 * d]


# d(ic)/d(a,b,c,d): four seed columns
SEED4 = [[1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
         [0, 1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 1, 0, 1, 0, -2, 0],
         [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, -2]]


def Gvec(Y):
    """Boundary conditions at T/12: y1 = 0, vx1 = 0, x2 = x3, vy2 = vy3."""
    return [Y[1], Y[6], Y[2] - Y[4], Y[9] - Y[11]]


def G_and_DG(x, with_D=True):
    Y0 = ic(*x)
    if with_D:
        for s in SEED4:
            Y0 += [arb(v) for v in s]
    st = {}
    Y = R.flow(Y0, h, n12, order, 4 if with_D else 0, 0, st)
    g = Gvec(Y[:12])
    if not with_D:
        return g, None, st
    cols = [Gvec(Y[12 + 12 * c: 24 + 12 * c]) for c in range(4)]
    DG = arb_mat(4, 4, [cols[c][r] for r in range(4) for c in range(4)])
    return g, DG, st


# ------------------------------------------------------------------ Stage A: Newton
log("# visionary_T022_eight.py   n12 = %d steps per T/12, Taylor order %d, %d bits" % (n12, order, bits))
log("# T = %s exactly;  step h = T/%d" % (T, 12 * n12))
x = [arb(s).mid() for s in ('0.97000436', '-0.24308753', '0.466203685', '0.43236573')]
prev = None
for it in range(12):
    g, DG, st = G_and_DG(x)
    gm = arb_mat(4, 1, [v.mid() for v in g])
    size = max(float(abs(v.mid())) for v in g)
    log("A  Newton %d: |G| = %.3e" % (it, size))
    if prev is not None and size > 1e-3 * prev and size < 1e-20:
        break                       # converged to the level of the integration error
    prev = size
    dx = R.mat_mid(DG).inv() * gm
    x = [(x[i] - dx[i, 0]).mid() for i in range(4)]
xc = x
log("A  centre x_c = (q1x, q1y, v1x, v1y) =")
for v in xc:
    log("     ", v.str(60, radius=False))

# ------------------------------------------------------------------ Stage B: Krawczyk
g, _, st0 = G_and_DG(xc, with_D=False)            # thin evaluation at the centre
gmat = arb_mat(4, 1, g)
_, DGc, _ = G_and_DG(xc)
C = R.mat_mid(R.mat_mid(DGc).inv())               # exact dyadic preconditioner
Cg = C * gmat
cg = max(float(abs(Cg[i, 0]).upper()) for i in range(4))
log("B  thin evaluation: max radius of G(x_c) = %.3e, |G(x_c)| <= %.3e, |C G(x_c)| <= %.3e"
    % (R.maxrad(g), max(float(abs(v).upper()) for v in g), cg))
r = arb(2) ** (int(__import__('math').floor(__import__('math').log2(cg))) + 12)   # box radius ~ 4096 |C G|
X = [xc[i] + PM1 * r for i in range(4)]
gX, DGX, stX = G_and_DG(X)                          # DG on the whole box
I4 = arb_mat(4, 4, [1 if i == j else 0 for i in range(4) for j in range(4)])
E = I4 - C * DGX
dX = arb_mat(4, 1, [PM1 * r] * 4)
Kd = (-1) * Cg + E * dX                             # K(X) - x_c
ok = all(abs(Kd[i, 0]) < r for i in range(4))
log("B  box radius r = %.3e;  ||I - C DG(X)||_inf <= %.3e;  max|K(X) - x_c| <= %.3e"
    % (float(r), float(R.norm_inf(E)), max(float(abs(Kd[i, 0]).upper()) for i in range(4))))
log("B  KRAWCZYK  K(X) subset int X :", ok)
if not ok:
    sys.exit("Krawczyk test failed")
# the zero lies in K(X) = x_c + Kd; use this smaller box from now on
Xs = [xc[i] + Kd[i, 0] for i in range(4)]
log("B  enclosure of the eight's initial condition x* (in Fix R0):")
names = ['q1x', 'q1y', 'v1x', 'v1y']
for i in range(4):
    log("      %s in %s" % (names[i], Xs[i].str(45)))

# ------------------------------------------------------------------ Stage C: full period
log("C  full-period integration of the box with 8 planar + 4 vertical variations ...")
Y0 = ic(*Xs)
# planar seeds: reduced coordinates (q1x,q1y,q2x,q2y,v1x,v1y,v2x,v2y), body 3 = -(1+2)
for k in range(8):
    col = [arb(0)] * 12
    base = 0 if k < 4 else 6
    kk = k % 4                       # 0..3 -> (body1 x, body1 y, body2 x, body2 y)
    col[base + kk] = arb(1)
    col[base + 4 + (kk % 2)] = arb(-1)
    Y0 += col
# vertical seeds: reduced (z1, z2, z1', z2'), z3 = -z1 - z2
for k in range(4):
    col = [arb(0)] * 6
    base = 0 if k < 2 else 3
    col[base + (k % 2)] = arb(1)
    col[base + 2] = arb(-1)
    Y0 += col
stC = {}
Y = list(Y0)
for seg in range(12):
    Y = R.flow(Y, h, n12, order, 8, 4, stC)
    log("C   t = %2d T/12: max radius %.3e (orbit %.3e), max remainder so far %.3e, elapsed %.0f s"
        % (seg + 1, R.maxrad(Y), R.maxrad(Y[:12]), stC['rem'], time.time() - t_start))
# closure check (the true orbit is periodic, so the image must meet the start box)
clos = [Y[i] - Y0[i] for i in range(12)]
log("C  closure check: phi_T(X) - X contains 0 in every component:", all(v.contains(0) for v in clos),
    "; max |phi_T(X) - X| <= %.3e" % max(float(abs(v).upper()) for v in clos))

RED = [0, 1, 2, 3, 6, 7, 8, 9]       # 12-index of the reduced coordinate i
M = arb_mat(8, 8)
for k in range(8):
    for i in range(8):
        M[i, k] = Y[12 + 12 * k + RED[i]]
VR = [0, 1, 3, 4]
V = arb_mat(4, 4)
vb = 12 + 96
for k in range(4):
    for i in range(4):
        V[i, k] = Y[vb + 6 * k + VR[i]]
log("C  max radius of M entries %.3e, of V entries %.3e"
    % (max(float(M[i, j].rad()) for i in range(8) for j in range(8)),
       max(float(V[i, j].rad()) for i in range(4) for j in range(4))))

# ------------------------------------------------------------------ Stage D: linear algebra
Ys = ic(*Xs)
F = R.rhs(Ys, 0, 0)
q = [(Ys[2 * i], Ys[2 * i + 1]) for i in range(3)]
v = [(Ys[6 + 2 * i], Ys[7 + 2 * i]) for i in range(3)]
acc = [(F[6 + 2 * i], F[7 + 2 * i]) for i in range(3)]


def Jr(p):
    return (-p[1], p[0])


def sub(p, s):
    return (p[0] - s[0], p[1] - s[1])


def flat(*ps):
    out = []
    for p in ps:
        out += [p[0], p[1]]
    return out


XH = flat(v[0], v[1], acc[0], acc[1])
XJ = flat(Jr(q[0]), Jr(q[1]), Jr(v[0]), Jr(v[1]))
neg = lambda p: (-p[0], -p[1])
dH = flat(neg(sub(acc[0], acc[2])), neg(sub(acc[1], acc[2])), sub(v[0], v[2]), sub(v[1], v[2]))
dJ = flat(neg(Jr(sub(v[0], v[2]))), neg(Jr(sub(v[1], v[2]))), Jr(sub(q[0], q[2])), Jr(sub(q[1], q[2])))
Ekin = sum((v[i][0] * v[i][0] + v[i][1] * v[i][1]) for i in range(3)) / 2
Upot = arb(0)
for (i, j) in R.PAIRS:
    d = sub(q[j], q[i])
    Upot = Upot + (d[0] * d[0] + d[1] * d[1]).rsqrt()
En = Ekin - Upot
Lang = sum(q[i][0] * v[i][1] - q[i][1] * v[i][0] for i in range(3))
Tarb = arb(T)
Tstar = Tarb * (-En) ** arb(fmpq(3, 2))
log("D  energy E in %s" % En.str(40))
log("D  angular momentum L in %s (exactly 0 on Fix R0)" % Lang.str(5))
log("D  T* = T |E|^(3/2) in %s" % Tstar.str(40))

# sanity (non-rigorous information): exact identities that must hold for the true orbit
col = lambda vec: arb_mat(len(vec), 1, vec)
row = lambda vec: arb_mat(1, len(vec), vec)
I8 = arb_mat(8, 8, [1 if i == j else 0 for i in range(8) for j in range(8)])
chk = [("(M-1) X_H", (M - I8) * col(XH)), ("(M-1) X_J", (M - I8) * col(XJ)),
       ("dH (M-1)", row(dH) * (M - I8)), ("dJ (M-1)", row(dJ) * (M - I8))]
for name, m in chk:
    e = m.entries()
    log("D  check %-10s contains 0: %s   (max |.| <= %.2e)"
        % (name, all(z.contains(0) for z in e), max(float(abs(z).upper()) for z in e)))

# bordered matrix of the relative periodic orbit problem
A = arb_mat(12, 12)
for i in range(8):
    for j in range(8):
        A[i, j] = M[i, j] - (1 if i == j else 0)
    A[i, 8] = XH[i]
    A[i, 9] = -XJ[i]
    A[i, 10] = dH[i]
    A[i, 11] = dJ[i]
for j in range(8):
    A[8, j] = dH[j]
    A[9, j] = dJ[j]
    A[10, j] = XH[j]
    A[11, j] = XJ[j]
rhsB = arb_mat(12, 2)
rhsB[8, 0] = 1     # d/dE
rhsB[9, 1] = 1     # d/dL
Xsol, eA = R.verified_solve(A, rhsB)
log("D  bordered 12x12 matrix A: ||I - C A||_inf <= %.3e < 1  ==> every matrix in [A] is invertible" % float(eA))
try:
    Xarb = A.solve(rhsB)
    agree = all(Xsol[i, j].overlaps(Xarb[i, j]) for i in range(12) for j in range(2))
    log("D  cross-check with arb_mat.solve: overlaps = %s" % agree)
    detA = A.det()
    log("D  det A in %s" % detA.str(30))
except Exception as ex:
    log("D  arb_mat.solve cross-check failed:", ex)
tau_E, th_E, tau_L, th_L = Xsol[8, 0], Xsol[9, 0], Xsol[8, 1], Xsol[9, 1]
sqE = (-En).sqrt()
chi = th_L
chistar = th_L / sqE
kappa = 1 / chistar
log("D  d tau / dE      in %s   (scaling predicts 3T/(2|E|) = %s)" % (tau_E.str(30), (3 * Tarb / (2 * (-En))).str(30)))
log("D  d theta / dE    in %s   (must contain 0)" % th_E.str(10))
log("D  d tau / dL      in %s   (must contain 0: Henon's relation)" % tau_L.str(10))
log("D  chi  = d theta/dL    in %s" % chi.str(40))
log("D  chi* = d theta/dL*   in %s" % chistar.str(40))
log("D  kappa = dL*/d theta  in %s" % kappa.str(40))
log("D  unfolding multipliers alpha_L, beta_L in %s, %s (must contain 0)" % (Xsol[10, 1].str(5), Xsol[11, 1].str(5)))

# planar stability indices:  tr M = 4 + a + b,  tr M^2 = a^2 + b^2
s1 = M.trace() - 4
s2 = (M * M).trace()
disc = 2 * s2 - s1 * s1
log("D  a + b in %s,  a^2 + b^2 in %s,  discriminant 2(a^2+b^2)-(a+b)^2 in %s" % (s1.str(30), s2.str(30), disc.str(30)))
if disc > 0:
    rt = disc.sqrt()
    a_idx = (s1 + rt) / 2
    b_idx = (s1 - rt) / 2
    log("D  a in %s" % a_idx.str(40))
    log("D  b in %s" % b_idx.str(40))
    log("D  2 - a in %s" % (2 - a_idx).str(30))
    nu1 = (a_idx / 2).acos() / (2 * arb.pi())
    nu2 = (b_idx / 2).acos() / (2 * arb.pi())
    log("D  rotation numbers nu1 in %s, nu2 in %s" % (nu1.str(30), nu2.str(30)))
    log("D  LINEAR STABILITY (reduced multipliers on the unit circle, distinct, none = +-1): %s"
        % bool((a_idx < 2) and (a_idx > -2) and (b_idx < 2) and (b_idx > -2) and (a_idx > b_idx)))
else:
    a_idx = b_idx = None
    log("D  discriminant not certified positive")

# vertical sector: tumbling tensor
qz = [(q[i][0], q[i][1]) for i in range(3)]
I4 = arb_mat(4, 4, [1 if i == j else 0 for i in range(4) for j in range(4)])


def full_v(u):          # reduced vertical state (z1,z2,z1',z2') -> (z[3], z'[3])
    return [u[0], u[1], -u[0] - u[1]], [u[2], u[3], -u[2] - u[3]]


def omega_v(u, w):
    zu, du = full_v(u)
    zw, dw = full_v(w)
    return sum(zu[i] * dw[i] - du[i] * zw[i] for i in range(3))


tilt = [[q[0][a], q[1][a], v[0][a], v[1][a]] for a in range(2)]       # tau_x, tau_y (reduced)


def pvec(u):
    return [omega_v(tilt[a], u) for a in range(2)]


VmI = V - I4
for a in range(2):
    e = (VmI * col(tilt[a])).entries()
    log("D  check (V-1) tilt_%s contains 0: %s (max |.| <= %.2e)"
        % ('xy'[a], all(z.contains(0) for z in e), max(float(abs(z).upper()) for z in e)))
log("D  check omega(tilt_x, tilt_y) = L contains 0: %s" % omega_v(tilt[0], tilt[1]).contains(0))
# two exact test vectors spanning a complement of the tilt plane: pure vertical velocities / positions
U = [[arb(0), arb(0), arb(1), arb(0)], [arb(1), arb(0), arb(0), arb(0)]]
P = arb_mat(2, 2)
for j in range(2):
    pj = pvec(U[j])
    P[0, j] = pj[0]
    P[1, j] = pj[1]
S = arb_mat(2, 2)
for i in range(2):
    Wi = (VmI * col(U[i])).entries()
    for j in range(2):
        S[i, j] = omega_v(Wi, U[j])
detP = P[0, 0] * P[1, 1] - P[0, 1] * P[1, 0]
log("D  det P (test vectors vs tilts) in %s (must not contain 0)" % detP.str(20))
Pinv = arb_mat(2, 2, [P[1, 1] / detP, -P[0, 1] / detP, -P[1, 0] / detP, P[0, 0] / detP])
Bt = Pinv.transpose() * S.transpose() * Pinv           # B = P^-T S^T P^-1
Bs = arb_mat(2, 2, [Bt[i, j] / sqE for i in range(2) for j in range(2)])   # scale-free B* = B/sqrt|E|
log("D  S symmetric? S01 - S10 in %s" % (S[0, 1] - S[1, 0]).str(5))
log("D  tumbling tensor B* = B/sqrt|E| (Delta c = B p; c = tilt coefficients):")
log("      B*_xx in %s" % Bs[0, 0].str(35))
log("      B*_xy in %s" % Bs[0, 1].str(10))
log("      B*_yx in %s" % Bs[1, 0].str(10))
log("      B*_yy in %s" % Bs[1, 1].str(35))
off = abs(Bs[0, 1]).max(abs(Bs[1, 0]))
offu = arb(off.upper())
b_short = Bs[0, 0] + PM1 * offu          # Gershgorin (B is symmetric for the true orbit)
b_long = Bs[1, 1] + PM1 * offu
log("D  eigenvalues (Gershgorin): b*_1 in %s  (tilt profile zeta ~ x: rotation about the SHORT axis y)" % b_short.str(35))
log("D                            b*_2 in %s  (tilt profile zeta ~ y: rotation about the LONG axis x)" % b_long.str(35))
sig = bool((chistar < b_long) and (b_long < 0) and (b_short > 0))
log("D  ORDER  chi* < b*_long < 0 < b*_short  (signature (-,-,+), middle axis = long axis): %s" % sig)
t4 = (1 - b_short / chistar) * (1 - b_long / chistar)
log("D  (T4) coefficient (1 - b1/chi)(1 - b2/chi) in %s" % t4.str(35))
rate = ((b_short - b_long) * (b_long - chistar)).sqrt() / abs(b_long)
log("D  (T3.3) predicted exponent of the long-axis family: sqrt((b_max-b_mid)(b_mid-b_min))/|b_mid| in %s" % rate.str(30))

# ------------------------------------------------------------------ certificate file
def bounds(xb, d=30):
    lo, hi = R.lo_hi(xb, d)
    return {"lower": lo, "upper": hi}


cert = {
    "what": "Moore's figure-eight, equal masses 1, G = 1, period fixed exactly",
    "T": str(T), "steps_per_T12": n12, "taylor_order": order, "bits": bits,
    "krawczyk": {"box_radius": float(r), "norm_I_minus_C_DG": float(R.norm_inf(E)), "passed": bool(ok)},
    "x_star": {names[i]: bounds(Xs[i], 45) for i in range(4)},
    "E": bounds(En), "Tstar": bounds(Tstar),
    "bordered_norm_I_minus_CA": float(eA),
    "chi": bounds(chi), "chi_star": bounds(chistar), "kappa": bounds(kappa),
    "a": bounds(a_idx) if a_idx is not None else None,
    "b": bounds(b_idx) if b_idx is not None else None,
    "two_minus_a": bounds(2 - a_idx) if a_idx is not None else None,
    "Bstar": {"xx": bounds(Bs[0, 0]), "xy": bounds(Bs[0, 1]), "yx": bounds(Bs[1, 0]), "yy": bounds(Bs[1, 1])},
    "b_short": bounds(b_short), "b_long": bounds(b_long),
    "order_chi_lt_blong_lt_0_lt_bshort": sig,
    "T4_coefficient": bounds(t4), "T3_exponent": bounds(rate),
    "max_remainder": stC['rem'], "seconds": time.time() - t_start,
}
with open(os.path.join(HERE, "visionary_T022_certificate%s.json" % tag), "w") as f:
    json.dump(cert, f, indent=1)
log("# certificate written; total time %.0f s" % (time.time() - t_start))
