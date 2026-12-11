"""
visionary_T022_rig.py -- a small RIGOROUS integrator for the planar Newtonian three-body problem,
its first variational equations and its out-of-plane (vertical) variational equations.

Arithmetic: Arb ball arithmetic through python-flint (every operation returns a ball that contains
the exact result; rounding is outward).  No floating-point number enters a certified quantity
except as the *midpoint* of a ball, i.e. as an exactly represented dyadic rational.

ODE step (Moore's interval Taylor method, direct form):
  for the autonomous polynomial-after-rsqrt system  y' = f(y)  and a ball vector Y0,
  (1) a-priori enclosure: find a ball vector D with  Y0 + [0,h] f(D)  contained in D.
      Then every solution starting in Y0 exists on [0,h] and stays in D (Picard operator maps
      C([0,h],D) into itself; f is C^1 on D because r_ij^2 > 0 is checked on D by rsqrt).
  (2) y(h) in  sum_{k<p} c_k(Y0) h^k + c_p(D) h^p   (Lagrange remainder, componentwise),
      where c_k(.) is the k-th Taylor coefficient of the solution as a function of the initial
      point, evaluated in ball arithmetic by automatic differentiation (truncated power series).
No Lohner/QR step: wrapping is paid for with working precision (hundreds of bits).

State layout (all masses 1; G = 1):
  y[0:6]   = x1,y1,x2,y2,x3,y3          positions
  y[6:12]  = vx1,vy1,...,vy3            velocities
  then nvar columns of 12 (planar variations, same layout)
  then nver columns of 6  (vertical: zeta1,zeta2,zeta3, zeta1',zeta2',zeta3')
"""
from flint import arb, arb_series, arb_mat, ctx, fmpq

PAIRS = ((0, 1), (0, 2), (1, 2))
PM1 = None  # ball [-1,1], created after precision is set


def setprec(bits):
    global PM1
    ctx.prec = bits
    PM1 = arb(0, 1)


def rhs(y, nvar, nver):
    """f(y) for the extended system.  Works for arb scalars and for arb_series."""
    n = 12 + 12 * nvar + 6 * nver
    out = [None] * n
    # positions' = velocities
    for i in range(6):
        out[i] = y[6 + i]
    acc = [0] * 6
    dacc = [[0] * 6 for _ in range(nvar)]
    zacc = [[0] * 3 for _ in range(nver)]
    vb = 12 + 12 * nvar
    for (i, j) in PAIRS:
        dx = y[2 * j] - y[2 * i]
        dy = y[2 * j + 1] - y[2 * i + 1]
        r2 = dx * dx + dy * dy
        rs = r2.rsqrt()            # fails (non-finite) if the ball r2 touches 0
        rs2 = rs * rs
        u = rs2 * rs               # r^-3
        fx = u * dx
        fy = u * dy
        acc[2 * i] = acc[2 * i] + fx
        acc[2 * i + 1] = acc[2 * i + 1] + fy
        acc[2 * j] = acc[2 * j] - fx
        acc[2 * j + 1] = acc[2 * j + 1] - fy
        if nvar:
            w3 = 3 * (u * rs2)     # 3 r^-5
            for c in range(nvar):
                b = 12 + 12 * c
                ddx = y[b + 2 * j] - y[b + 2 * i]
                ddy = y[b + 2 * j + 1] - y[b + 2 * i + 1]
                s = dx * ddx + dy * ddy
                t = w3 * s
                gx = u * ddx - t * dx
                gy = u * ddy - t * dy
                da = dacc[c]
                da[2 * i] = da[2 * i] + gx
                da[2 * i + 1] = da[2 * i + 1] + gy
                da[2 * j] = da[2 * j] - gx
                da[2 * j + 1] = da[2 * j + 1] - gy
        for c in range(nver):
            b = vb + 6 * c
            g = u * (y[b + j] - y[b + i])
            za = zacc[c]
            za[i] = za[i] + g
            za[j] = za[j] - g
    for i in range(6):
        out[6 + i] = acc[i]
    for c in range(nvar):
        b = 12 + 12 * c
        for i in range(6):
            out[b + i] = y[b + 6 + i]
            out[b + 6 + i] = dacc[c][i]
    for c in range(nver):
        b = vb + 6 * c
        for i in range(3):
            out[b + i] = y[b + 3 + i]
            out[b + 3 + i] = zacc[c][i]
    return out


def taylor(y0, p, nvar, nver):
    """Taylor coefficients c_0..c_p of the solution through y0 (ball vector): list of lists."""
    n = len(y0)
    ctx.cap = p + 2
    co = [[y0[i]] for i in range(n)]
    for j in range(1, p + 1):
        Y = [arb_series(co[i], prec=j) for i in range(n)]
        F = rhs(Y, nvar, nver)
        for i in range(n):
            Fi = F[i]
            if isinstance(Fi, arb_series):
                cf = Fi.coeffs()
                ck = cf[j - 1] if len(cf) >= j else arb(0)
            else:                       # int 0 or an arb constant (cannot happen for j>1 terms)
                ck = arb(Fi) if j == 1 else arb(0)
            co[i].append(ck / j)
    return co


def finite(v):
    return all(x.is_finite() for x in v)


def enclosure(Y0, h, nvar, nver, maxit=40):
    """A-priori enclosure D with Y0 + [0,h] f(D) subset D.  Returns D."""
    tI = arb(0).union(h)
    n = len(Y0)
    tiny = arb(2) ** (-(ctx.prec - 8))
    F0 = rhs(Y0, nvar, nver)
    Dn = [Y0[i] + tI * F0[i] for i in range(n)]
    for it in range(maxit):
        # candidate: the last image, inflated by 10% of its radius (plus a rounding cushion)
        D = [Dn[i] + PM1 * (Dn[i].rad() / 10 + abs(Dn[i].mid()) * tiny + tiny) for i in range(n)]
        FD = rhs(D, nvar, nver)
        if not finite(FD):
            raise ArithmeticError("enclosure: non-finite field (step too large?)")
        Dn = [Y0[i] + tI * FD[i] for i in range(n)]
        if all(D[i].contains(Dn[i]) for i in range(n)):
            return D
    raise ArithmeticError("enclosure: no a-priori enclosure found")


def step(Y0, h, p, nvar, nver, stats=None):
    """One rigorous step of length h (arb ball containing the exact step) and order p."""
    n = len(Y0)
    D = enclosure(Y0, h, nvar, nver)
    C0 = taylor(Y0, p - 1, nvar, nver)
    CD = taylor(D, p, nvar, nver)
    hp = [arb(1)]
    for k in range(p):
        hp.append(hp[-1] * h)
    Y1 = []
    worst = arb(0)
    for i in range(n):
        s = arb(0)
        for k in range(p - 1, -1, -1):
            s = s + C0[i][k] * hp[k]
        rem = CD[i][p] * hp[p]
        if stats is not None:
            worst = worst.max(abs(rem).upper() if hasattr(abs(rem), 'upper') else abs(rem))
        Y1.append(s + rem)
    if not finite(Y1):
        raise ArithmeticError("step: non-finite result")
    if stats is not None:
        stats['rem'] = max(stats.get('rem', 0.0), float(worst))
    return Y1


def flow(Y0, h, nsteps, p, nvar, nver, stats=None, callback=None):
    Y = list(Y0)
    for k in range(nsteps):
        Y = step(Y, h, p, nvar, nver, stats)
        if callback is not None:
            callback(k + 1, Y)
    return Y


# ---------------------------------------------------------------- helpers

def maxrad(v):
    return max(float(x.rad()) for x in v)


def mid(v):
    return [x.mid() for x in v]


def mat(rows):
    return arb_mat(rows)


def mat_mid(A):
    return arb_mat(A.nrows(), A.ncols(), [A[i, j].mid() for i in range(A.nrows()) for j in range(A.ncols())])


def norm_inf(A):
    """Rigorous upper bound (an exact arb) for the infinity norm of a ball matrix."""
    best = arb(0)
    for i in range(A.nrows()):
        s = arb(0)
        for j in range(A.ncols()):
            s = s + arb(abs(A[i, j]).upper())
        best = best.max(arb(s.upper()))
    return arb(best.upper())


def verified_solve(A, B):
    """Rigorous solution set enclosure of A X = B for a ball matrix A (hand-made check, independent
    of arb_mat.solve):  C ~ mid(A)^-1,  E = I - C A,  if ||E||_inf < 1 then every matrix in A is
    invertible and  X in C B + [-1,1] * ||E|| ||C B|| / (1 - ||E||)   (entrywise, inf-norm bound
    column by column).  Returns (X, ||E|| upper bound)."""
    n = A.nrows()
    C = mat_mid(mat_mid(A).inv())
    I = arb_mat(n, n, [1 if i == j else 0 for i in range(n) for j in range(n)])
    E = I - C * A
    e = norm_inf(E)
    if not (e < 1):
        raise ArithmeticError("verified_solve: ||I - C A|| = %s not < 1" % e)
    CB = C * B
    X = arb_mat(CB.nrows(), CB.ncols())
    for j in range(CB.ncols()):
        colmax = arb(0)
        for i in range(CB.nrows()):
            colmax = colmax.max(arb(abs(CB[i, j]).upper()))
        bound = arb((e * colmax / (1 - e)).upper())
        for i in range(CB.nrows()):
            X[i, j] = CB[i, j] + PM1 * bound
    return X, e


def fmt(x, d=20):
    return x.str(d)


def lo_hi(x, d=25):
    """Decimal strings that bound the ball from outside (lower rounded down, upper rounded up)."""
    return (x.lower().str(d, radius=False), x.upper().str(d, radius=False))
