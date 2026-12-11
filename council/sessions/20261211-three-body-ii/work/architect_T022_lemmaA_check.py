"""ARCHITECT T022: numerical reading of the statements proved in lean/Ouroboros/ThreeBody/LawK.lean.
Random symplectic maps of R^{2n} fixing two omega-orthogonal vectors; random adapted frames (X; Y; w).
Checks, with the index conventions of the Lean file (b.repr coordinates, rows X,w / columns Y,w):
  (a) toMatrix_X_col, toMatrix_Y_row: M-1 kills S and lands in C
  (b) det_hillMatrix_schur:  det N = det(P_red-1) * det(B^T - u (P_red-1)^{-1} l)
  (c) det_hillMatrix_indep:  det N equal in two adapted frames with the same X
  (d) det_betaGram:          det beta = det N * det omega|_w
  (e) Hill brick: det(M-1) = (-1)^n det B det S; S symmetric; (M-1)^T J = Phi^T G Phi
"""
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(20261211)

def Jmat(n):
    Z = np.zeros((n, n)); I = np.eye(n)
    return np.block([[Z, I], [-I, Z]])          # omega(u,v) = u^T J v = xi_u.pi_v - pi_u.xi_v  (Lean: Jc)

def random_fixing(n, k=2, nfac=3, scale=0.6):
    """symplectic M with M e_a = e_a (a<k): product of exp(J^{-1}... ) flows of quadratic h with Hess h e_a = 0."""
    J = Jmat(n); M = np.eye(2 * n)
    for _ in range(nfac):
        K = rng.normal(size=(2 * n, 2 * n)) * scale; K = K + K.T
        K[:k, :] = 0; K[:, :k] = 0
        M = M @ expm(np.linalg.solve(J.T, K))   # X_h = J^{-T} K z  => preserves u^T J v
    return M

def random_frame(n, k=2):
    """columns: X_a = e_a ; Y_a = e_{n+a} + (C-part) ; w_i = basis of C mod S, mixed, plus X-parts."""
    N = 2 * n; E = np.eye(N)
    X = E[:, :k]
    rest = [i for i in range(N) if not (i < k or n <= i < n + k)]
    C0 = E[:, rest]                                   # complement of S in C
    m = len(rest)
    w = C0 @ rng.normal(size=(m, m)) + X @ rng.normal(size=(k, m))
    Y = E[:, n:n + k] + X @ rng.normal(size=(k, k)) + C0 @ rng.normal(size=(m, k))
    return np.hstack([X, Y, w])

def hill(F, M, k=2):
    N = F.shape[0]; m = N - 2 * k
    A = np.linalg.solve(F, (M - np.eye(N)) @ F)       # toMatrix b b (M-1): column j = coords of (M-1) b_j
    rows = list(range(k)) + list(range(2 * k, N)); cols = list(range(k, N))
    return A, A[np.ix_(rows, cols)]

worst = dict(a=0, b=0, c=0, d=0, e1=0, e2=0, e3=0, symp=0)
for trial in range(8):
    n, k = 4, 2
    J = Jmat(n); M = random_fixing(n, k)
    worst['symp'] = max(worst['symp'], np.abs(M.T @ J @ M - J).max())
    F1, F2 = random_frame(n, k), random_frame(n, k)
    A1, N1 = hill(F1, M, k); A2, N2 = hill(F2, M, k)
    worst['a'] = max(worst['a'], np.abs(A1[:, :k]).max(), np.abs(A1[k:2 * k, :]).max())
    Bt, u, l, Pm1 = N1[:k, :k], N1[:k, k:], N1[k:, :k], N1[k:, k:]
    schur = np.linalg.det(Pm1) * np.linalg.det(Bt - u @ np.linalg.solve(Pm1, l))
    worst['b'] = max(worst['b'], abs(np.linalg.det(N1) / schur - 1))
    worst['c'] = max(worst['c'], abs(np.linalg.det(N2) / np.linalg.det(N1) - 1))
    Yw = F1[:, k:]; w = F1[:, 2 * k:]
    beta = ((M - np.eye(2 * n)) @ Yw).T @ J @ Yw       # beta_ij = omega((M-1) b_i, b_j)
    worst['d'] = max(worst['d'], abs(np.linalg.det(beta) / (np.linalg.det(N1) * np.linalg.det(w.T @ J @ w)) - 1))
    # Hill brick on a generic symplectic matrix (no fixed vectors needed)
    G = random_fixing(n, 0)
    A, B, C, D = G[:n, :n], G[:n, n:], G[n:, :n], G[n:, n:]
    S = C + (D - np.eye(n)) @ np.linalg.solve(B, np.eye(n) - A)
    worst['e1'] = max(worst['e1'], abs(np.linalg.det(G - np.eye(2 * n)) / ((-1) ** n * np.linalg.det(B) * np.linalg.det(S)) - 1))
    worst['e2'] = max(worst['e2'], np.abs(S - S.T).max())
    Bi = np.linalg.inv(B)
    Phi = np.block([[np.eye(n), np.zeros((n, n))], [A - np.eye(n), B]])
    Gm = np.block([[-S.T, np.zeros((n, n))], [-(Bi @ (A - np.eye(n)) + Bi.T @ (D - np.eye(n)).T), Bi]])
    worst['e3'] = max(worst['e3'], np.abs((G - np.eye(2 * n)).T @ J - Phi.T @ Gm @ Phi).max())
for key, val in worst.items():
    print(f"{key:5s} worst residual {val:.2e}")
