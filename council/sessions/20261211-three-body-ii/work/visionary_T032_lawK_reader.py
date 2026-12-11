"""
visionary_T032_lawK_reader.py -- second reader's numerical test of the Lean statements
  LawK.AdaptedFrame.lemmaT, lawK_tangent_det, lawK_tangent, lawK_tangent_scaled, lawK_turning_points,
  AdaptedFrame.hill_det_tumbling
with the index conventions of lean/Ouroboros/ThreeBody/LawK.lean, written from the Lean text alone
(no line shared with work/architect_T028_lemmaT_check.py, which I did not open).

Model: W = R^k (x) + R^k (y) + R^{2m} (w), omega = sum dx_a ^ dy_a + omega_w, so that omega(X_a, v) = y_a(v).
M = exp(Hamiltonian matrix of a quadratic h(y, w)): symplectic, fixes every X_a, otherwise generic.
The frame (X ; Y' ; w') has ARBITRARY duals Y'_a = Y_a + (X, w)-terms and an arbitrary basis w' of the
w-space with arbitrary X-components, as `AdaptedFrame` allows.
  hillMatrix = rows (X, w), columns (Y, w) of the matrix of M - 1 in the frame      (Lean: `hillMatrix`)
  redMap     = rows w, columns w of the matrix of M in the frame                    (Lean: `redMap`)
"""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(20261211)


def build(k, m, Rtarget_fn):
    """Return (Mmat, Bas, R) with response R = Rtarget_fn(R_C) prescribed (symmetric k x k)."""
    n = 2 * k + 2 * m
    Jw = np.block([[np.zeros((m, m)), np.eye(m)], [-np.eye(m), np.zeros((m, m))]])
    C = rng.normal(size=(k, 2 * m))
    D = rng.normal(size=(2 * m, 2 * m)); D = D + D.T

    def Mof(A):
        # h = 1/2 y A y + y C w + 1/2 w D w ;  xdot = A y + C w ; ydot = 0 ; omega_w(wdot, .) = dh/dw
        # with omega_w(u, v) = u^T Jw v:  Jw^T wdot ... (wdot^T Jw) = (C^T y + D w)^T  =>  wdot = Jw (C^T y + D w)  [Jw^T = -Jw, Jw^-1 = -Jw]
        H = np.zeros((n, n))
        H[0:k, k:2 * k] = A
        H[0:k, 2 * k:] = C
        H[2 * k:, k:2 * k] = Jw @ C.T
        H[2 * k:, 2 * k:] = Jw @ D
        return expm(H)

    def response(Mm):
        Mxy, Mxw = Mm[0:k, k:2 * k], Mm[0:k, 2 * k:]
        Mwy, Mww = Mm[2 * k:, k:2 * k], Mm[2 * k:, 2 * k:]
        G = -np.linalg.solve(Mww - np.eye(2 * m), Mwy)          # w(y)
        return Mxy + Mxw @ G, G

    R_C, _ = response(Mof(np.zeros((k, k))))
    Rt = Rtarget_fn(R_C)
    Mm = Mof(Rt - R_C)
    R, G = response(Mm)
    assert np.allclose(R, Rt, atol=1e-9), np.abs(R - Rt).max()
    # symplecticity and fixed vectors
    Om = np.zeros((n, n)); Om[0:k, k:2 * k] = np.eye(k); Om[k:2 * k, 0:k] = -np.eye(k); Om[2 * k:, 2 * k:] = Jw
    assert np.allclose(Mm.T @ Om @ Mm, Om, atol=1e-9)
    assert np.allclose(Mm[:, 0:k], np.eye(n)[:, 0:k])
    # an adapted frame with arbitrary duals
    Bas = np.eye(n)
    Bas[0:k, k:2 * k] += rng.normal(size=(k, k))                # Y' gets X-components
    Bas[2 * k:, k:2 * k] += rng.normal(size=(2 * m, k))         # Y' gets w-components
    Wb = rng.normal(size=(2 * m, 2 * m))
    Bas[2 * k:, 2 * k:] = Wb                                    # w' arbitrary basis of the w-space
    Bas[0:k, 2 * k:] = rng.normal(size=(k, 2 * m))              # w' gets X-components
    # check the frame is adapted: omega(X_a, Y'_b) = delta, omega(X_a, w'_i) = 0
    Gram = Bas.T @ Om @ Bas
    assert np.allclose(Gram[0:k, k:2 * k], np.eye(k)) and np.allclose(Gram[0:k, 2 * k:], 0) and np.allclose(Gram[0:k, 0:k], 0)
    return Mm, Bas, R, G, Om


def hill_and_red(Mm, Bas, k, m):
    n = Mm.shape[0]
    A = np.linalg.solve(Bas, (Mm - np.eye(n)) @ Bas)            # matrix of M - 1 in the frame
    rows = list(range(0, k)) + list(range(2 * k, n))            # X, w
    cols = list(range(k, n))                                    # Y, w
    N = A[np.ix_(rows, cols)]
    P = np.linalg.solve(Bas, Mm @ Bas)[2 * k:, 2 * k:]
    return N, P


def vec_with_pairings(y, G, k, m, xpart):
    """v with omega(X_a, v) = y_a and (M - 1) v in span X ; arbitrary X-part."""
    return np.concatenate([xpart, y, G @ y])


print("A. lawK_tangent_det / lawK_tangent / lawK_tangent_scaled / lawK_turning_points   (kappa = Fin 2)")
worst = 0.0
for trial in range(12):
    m = 1 + trial % 3                                           # dim C/S = 2, 4, 6 (even, as hι asks)
    E = -abs(rng.normal()) - 0.3
    L = rng.normal() + (2.0 if trial % 2 else -2.0)
    tau = abs(rng.normal()) + 0.5
    c, e = -3 * tau, -2 * E
    special = 3 if trial % 4 == 3 else 0                        # 3: a theta-fold (H = 0 forced by r12 = 0)

    def Rt(RC):
        r12 = 0.0 if special == 3 else rng.normal()             # r12 = 0  <=>  det R = 0  <=>  H = 0
        return np.array([[(c - r12 * L) / e, r12], [r12, -r12 * e / L]])   # symmetric, R (e, L) = (c, 0)

    Mm, Bas, R, G, Om = build(2, m, Rt)
    N, P = hill_and_red(Mm, Bas, 2, m)
    Ep, Lp = rng.normal(size=2)
    b_z = R @ np.array([Ep, Lp]); taup, thp = -b_z[0], b_z[1]
    zp = vec_with_pairings(np.array([Ep, Lp]), G, 2, m, rng.normal(size=2))
    Z = vec_with_pairings(np.array([e, L]), G, 2, m, rng.normal(size=2))
    X = np.eye(Mm.shape[0])[:, 0:2]
    I = np.eye(Mm.shape[0])
    # the hypotheses hz, hZ, hE', hL', he, hL of the Lean theorem
    assert np.allclose((Mm - I) @ zp, -taup * X[:, 0] + thp * X[:, 1], atol=1e-8)
    assert np.allclose((Mm - I) @ Z, c * X[:, 0], atol=1e-8)
    assert np.allclose([X[:, 0] @ Om @ zp, X[:, 1] @ Om @ zp, X[:, 0] @ Om @ Z, X[:, 1] @ Om @ Z], [Ep, Lp, e, L])
    detN, detPm1, Delta = np.linalg.det(N), np.linalg.det(P - np.eye(2 * m)), np.linalg.det(np.eye(2 * m) - P)
    # lawK_tangent_det
    r1 = detN * (Ep * L - e * Lp) + (c * thp) * detPm1
    # lawK_tangent
    r2 = detN * (Ep * L + 2 * E * Lp) - 3 * tau * thp * detPm1
    # lawK_tangent_scaled:  Delta * theta' = -( 2E^2 / (3 (tau * (-E) sqrt(-E))) * H * Lstar' )
    Lstarp = -(Ep * L + 2 * E * Lp) / (2 * np.sqrt(-E))
    lhs = Delta * thp
    rhs = -(2 * E ** 2 / (3 * (tau * (-E) * np.sqrt(-E))) * detN * Lstarp)
    Hstar = 2 * E ** 2 / (3 * (tau * (-E) * np.sqrt(-E))) * detN
    scale = (abs(Delta) + abs(Hstar)) * max(abs(thp), abs(Lstarp)) * max(1.0, abs(L), abs(E), tau)
    err = max(abs(r1), abs(r2), abs(lhs - rhs)) / scale
    worst = max(worst, err)
    note = ""
    if special == 3:
        note = "  [theta-fold: theta' = %.1e, L*' = %+.3f : H/||N||^dim = %.1e (must vanish), Delta = %+.3f (does not)]" % (thp, Lstarp, detN / np.linalg.norm(N, 2) ** N.shape[0], Delta)
    print("   trial %2d  dim C/S = %d   Delta*theta' = %+.6e   -H* L*' = %+.6e   rel.err %.1e%s"
          % (trial, 2 * m, lhs, rhs, err, note))
print("   worst relative residual of the three identities: %.2e" % worst)

print("A'. an L*-fold: the hypotheses of lawK_turning_points (a) with theta' != 0, L*' = 0 are satisfiable, and force Delta = 0")
# In a model with Delta != 0 and H != 0 a tangent with L*' = 0 is parallel to the scaling vector and has theta' = 0
# (that is the theorem).  Here the w-space gets one more pair (q, p) with h2 = s p^2/2 + (C2.y) p + (C3.y) q,
# C3 orthogonal to the pairings (e, L) of Z: P_red has a Jordan block at 1, z' = d/dq has E' = L' = 0 and
# (M - 1) z' = C3 in span X with theta' = C3_J != 0.  ker(M - 1) is still span X, so H != 0: a simple fold.
for trial in range(3):
    m = 2 + trial
    k = 2
    n = 2 * k + 2 * m
    E = -abs(rng.normal()) - 0.3; L = rng.normal() + 2.0; tau = abs(rng.normal()) + 0.5
    c, e = -3 * tau, -2 * E
    Jw = np.block([[np.zeros((m, m)), np.eye(m)], [-np.eye(m), np.zeros((m, m))]])
    ql, pl = m - 1, 2 * m - 1
    C = rng.normal(size=(k, 2 * m)); D = rng.normal(size=(2 * m, 2 * m)); D = D + D.T
    for j in (ql, pl):
        D[j, :] = 0; D[:, j] = 0
    D[pl, pl] = rng.normal() + 2.0                              # h2 = s p^2 / 2 : a Jordan block at 1 (saddle-node)
    C[:, ql] = (rng.normal() + 2.0) * np.array([L, -e])         # C3 orthogonal to the pairings of Z
    yZ = np.array([e, L])

    def Mof(A):
        H = np.zeros((n, n)); H[0:k, k:2 * k] = A; H[0:k, 2 * k:] = C; H[2 * k:, k:2 * k] = Jw @ C.T; H[2 * k:, 2 * k:] = Jw @ D
        return expm(H)

    def Zof(Mm):
        Mww, Mwy = Mm[2 * k:, 2 * k:], Mm[2 * k:, k:2 * k]
        w, *_ = np.linalg.lstsq(Mww - np.eye(2 * m), -Mwy @ yZ, rcond=None)
        return np.concatenate([rng.normal(size=2), yZ, w])

    M0 = Mof(np.zeros((k, k))); Z0 = Zof(M0); r0 = ((M0 - np.eye(n)) @ Z0)
    assert np.allclose(r0[k:], 0, atol=1e-9)
    d = np.array([c, 0.0]) - r0[:k]
    A = (np.outer(d, yZ) + np.outer(yZ, d)) / (yZ @ yZ) - (yZ @ d) * np.outer(yZ, yZ) / (yZ @ yZ) ** 2
    Mm = Mof(A); Z = Zof(Mm)
    I = np.eye(n); X = I[:, 0:2]
    Om = np.zeros((n, n)); Om[0:k, k:2 * k] = np.eye(k); Om[k:2 * k, 0:k] = -np.eye(k); Om[2 * k:, 2 * k:] = Jw
    assert np.allclose(Mm.T @ Om @ Mm, Om, atol=1e-9)
    assert np.allclose((Mm - I) @ Z, c * X[:, 0], atol=1e-8)
    zp = np.zeros(n); zp[2 * k + ql] = 1.0; zp[:2] = rng.normal(size=2)
    bz = (Mm - I) @ zp
    assert np.allclose(bz[k:], 0, atol=1e-9)
    taup, thp = -bz[0], bz[1]
    Ep, Lp = X[:, 0] @ Om @ zp, X[:, 1] @ Om @ zp
    Bas = np.eye(n)
    Bas[0:k, k:2 * k] += rng.normal(size=(k, k)); Bas[2 * k:, k:2 * k] += rng.normal(size=(2 * m, k))
    Bas[2 * k:, 2 * k:] = rng.normal(size=(2 * m, 2 * m)); Bas[0:k, 2 * k:] = rng.normal(size=(k, 2 * m))
    N, P = hill_and_red(Mm, Bas, k, m)
    Delta, detN = np.linalg.det(np.eye(2 * m) - P), np.linalg.det(N)
    Lstarp = -(Ep * L + 2 * E * Lp) / (2 * np.sqrt(-E))
    print("   trial %d  dim C/S = %d   E' = %.1e, L' = %.1e, L*' = %.1e, theta' = %+.4f :  Delta/||P-1||^dim = %.1e (must vanish),  H = %+.4e (does not)"
          % (trial, 2 * m, Ep, Lp, Lstarp, thp, Delta / np.linalg.norm(P - np.eye(2 * m), 2) ** (2 * m), detN))

print("B. AdaptedFrame.hill_det_tumbling   (kappa = Unit + Fin 3:  X_H and three rotation fields)")
worst = 0.0
for trial in range(8):
    m = 1 + trial % 3
    c, e = rng.normal() - 3.0, rng.normal() + 2.5
    T = rng.normal(size=(3, 3)); T = T + T.T
    if trial == 7:
        T[:, 2] = T[:, 0]; T[2, :] = T[0, :]                    # singular tumbling tensor: both sides must vanish

    def Rt(RC):
        Rr = np.zeros((4, 4)); Rr[0, 0] = c / e; Rr[1:, 1:] = T
        return Rr

    Mm, Bas, R, G, Om = build(4, m, Rt)
    N, P = hill_and_red(Mm, Bas, 4, m)
    n = Mm.shape[0]; I = np.eye(n); X = I[:, 0:4]
    Z = vec_with_pairings(np.array([e, 0, 0, 0.0]), G, 4, m, rng.normal(size=4))
    Y = [vec_with_pairings(np.eye(4)[r + 1], G, 4, m, rng.normal(size=4)) for r in range(3)]
    assert np.allclose((Mm - I) @ Z, c * X[:, 0], atol=1e-8)
    for r in range(3):
        assert np.allclose((Mm - I) @ Y[r], X[:, 1:] @ T[r], atol=1e-8)       # no X_H term
    lhs = np.linalg.det(N) * e
    rhs = c * np.linalg.det(T) * np.linalg.det(P - np.eye(2 * m))
    scale = abs(e) * np.linalg.norm(N, 2) ** N.shape[0] if trial == 7 else abs(lhs) + abs(rhs)
    err = abs(lhs - rhs) / scale
    worst = max(worst, err)
    print("   trial %d  dim C/S = %d   H*e = %+.6e   c det(T) det(P_red-1) = %+.6e   rel.err %.1e%s"
          % (trial, 2 * m, lhs, rhs, err, "   [det T = 0: both sides vanish; error relative to |e| ||N||^dim]" if trial == 7 else ""))
print("   worst relative residual: %.2e" % worst)

print("C. the eight, signs only (numbers of Theorem E; Newton c/e = 3 tau / 2E < 0):")
chi, bl, bs, a, b = -14.36405130590127, -3.934851531355182, 1.460012776469263, 1.997199964184077, -0.595193335037426
Delta = (2 - a) * (2 - b)
print("   planar : sign H = sign( (3tau/2E) chi Delta )         = %+d  -> index even  (2)" % np.sign(-chi * Delta))
print("   spatial: sign H = sign( (3tau/2E) b_l b_s chi Delta ) = %+d  -> index odd   (7)" % np.sign(-bl * bs * chi * Delta))
