"""ARCHITECT T028: numerical reading of `AdaptedFrame.lemmaT` / `lawK_tangent_det` (lean/Ouroboros/ThreeBody/LawK.lean).
Random symplectic M on R^{2n} fixing X_1, X_2 (omega-orthogonal); random adapted frame (X; Y; w) with ARBITRARY duals Y;
random vectors y_c with (M-1) y_c in span X (not dual to X, pairing matrix Pg generic or singular).
Lean conventions: (M-1) y_c = sum_a B[c,a] X_a ;  Pg[a,c] = omega(X_a, y_c) ;  N = rows (X,w) x columns (Y,w) of M-1.
Claim:  det N * det Pg = det B * det(P_red - 1).
"""
import numpy as np, importlib.util, sys, os
spec = importlib.util.spec_from_file_location("lemA", os.path.join(os.path.dirname(os.path.abspath(__file__)), "architect_T022_lemmaA_check.py"))
import io, contextlib
lemA = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(lemA)
rng = np.random.default_rng(27)
n, k = 4, 2
J = lemA.Jmat(n); N2 = 2 * n
worst = 0.0; worst_abs = 0.0; rows = []
for trial in range(12):
    M = lemA.random_fixing(n, k)
    F = lemA.random_frame(n, k)
    A, Nm = lemA.hill(F, M, k)
    X = F[:, :k]
    # tangent vectors: (M-1) t_a = X_a  (least squares; residual must vanish since im(M-1) = C contains S)
    t = np.linalg.lstsq(M - np.eye(N2), X, rcond=None)[0]
    assert np.abs((M - np.eye(N2)) @ t - X).max() < 1e-9
    mix = rng.normal(size=(k, k))
    if trial % 3 == 1:                      # singular pairing: second vector in C but not in S -> impossible generically;
        mix[1] = 0.0                        # so take y_2 in S: both sides must vanish
    if trial % 3 == 2:                      # singular B with y not in S: y_2 = y_1 + (element of S)
        mix[1] = mix[0]
    y = t @ mix.T + X @ rng.normal(size=(k, k))        # y_c = sum_a mix[c,a] t_a + S-part
    B = np.linalg.lstsq(X, (M - np.eye(N2)) @ y, rcond=None)[0].T     # (M-1) y_c = sum_a B[c,a] X_a
    assert np.abs((M - np.eye(N2)) @ y - X @ B.T).max() < 1e-9
    Pg = X.T @ J @ y                                    # Pg[a,c] = omega(X_a, y_c)
    Pm1 = Nm[k:, k:]
    lhs = np.linalg.det(Nm) * np.linalg.det(Pg); rhs = np.linalg.det(B) * np.linalg.det(Pm1)
    scale = abs(np.linalg.det(Nm)) * np.abs(Pg).max() ** 2 + 1e-300
    rows.append((trial, trial % 3, lhs, rhs))
    worst_abs = max(worst_abs, abs(lhs - rhs) / scale)
for r in rows:
    print("trial %2d  case %d   det N det Pg = % .10e   det B det(P_red-1) = % .10e" % r)
print("worst |lhs - rhs| / (|det N| max|Pg|^2) = %.2e" % worst_abs)

# Newton instance of lawK_tangent_det, pure algebra of the 2x2 determinants (sympy)
import sympy as sp
tp, thp, c, e, L, Ep, Lp, E, tau = sp.symbols("taup thetap c e L Ep Lp E tau")
Bm = sp.Matrix([[-tp, thp], [c, 0]]); Pm = sp.Matrix([[Ep, e], [Lp, L]])
print("det B  =", sp.factor(Bm.det()), "   det Pg =", sp.expand(Pm.det()))
print("Newton (c=-3 tau, e=-2E): det B =", Bm.det().subs(c, -3 * tau), "  det Pg =", sp.expand(Pm.det().subs(e, -2 * E)))
s = sp.symbols("s"); Ef = sp.Function("E")(s); Lf = sp.Function("L")(s)
Lstar = Lf * sp.sqrt(-Ef)
print("d(L sqrt(-E))/ds + (E' L + 2 E L')/(2 sqrt(-E)) =", sp.simplify(sp.diff(Lstar, s) + (sp.diff(Ef, s) * Lf + 2 * Ef * sp.diff(Lf, s)) / (2 * sp.sqrt(-Ef))))
