"""SKEPTIC T022, audit of CRAFTSMAN T021 par. 1.3 (parity lemma), part A: the ALGEBRA, on random symplectic matrices.
Claim: M = [[A,B],[C,D]] symplectic on R^{2n}, det B != 0, S = C + (D-1) B^{-1} (1-A), K = ker(M-1), k = dim K. Then
   beta(u,v) = omega((M-1)u, v) descends to V/K, is NON-DEGENERATE there (my addition), and
   sign det beta|_{V/K} = (-1)^{n-k} (-1)^{neg S} sign det B.
Random M with prescribed k: M = Phi (N_k (+) R) Phi^{-1}, N_k = [[1,S0],[0,1]] (S0 symmetric invertible), R random symplectic
without eigenvalue 1, Phi random symplectic.  omega(u,v) = xi_u.pi_v - pi_u.xi_v."""
import numpy as np, scipy.linalg as la
rng = np.random.default_rng(20261211)
def J(n): return np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
def rand_sp(n, scale=1.0):
    A = rng.normal(size=(2*n, 2*n)); H = (A+A.T)/2*scale
    return la.expm(J(n) @ H)
def blocksum(M1, M2):
    n1 = M1.shape[0]//2; n2 = M2.shape[0]//2; n = n1+n2; M = np.zeros((2*n, 2*n))
    i1 = list(range(n1))+list(range(n, n+n1)); i2 = list(range(n1, n))+list(range(n+n1, 2*n))
    M[np.ix_(i1, i1)] = M1; M[np.ix_(i2, i2)] = M2; return M
tot = 0; bad = 0; degenerate = 0; tab = {}
for trial in range(40000):
    n = rng.integers(1, 6); k = rng.integers(0, n+1)
    parts = []
    if k:
        S0 = rng.normal(size=(k, k)); S0 = S0+S0.T
        parts.append(np.block([[np.eye(k), S0], [np.zeros((k, k)), np.eye(k)]]))
    if n-k: parts.append(rand_sp(n-k, 0.7))
    M = parts[0] if len(parts) == 1 else blocksum(parts[0], parts[1])
    Phi = rand_sp(n, 0.5); M = Phi @ M @ np.linalg.inv(Phi)
    A, B, C, D = M[:n, :n], M[:n, n:], M[n:, :n], M[n:, n:]
    if abs(np.linalg.det(B)) < 1e-6 or np.linalg.cond(M) > 1e8: continue
    Sm = C + (D-np.eye(n)) @ np.linalg.solve(B, np.eye(n)-A)
    asym = np.abs(Sm-Sm.T).max()/max(1, np.abs(Sm).max())
    w = np.linalg.eigvalsh((Sm+Sm.T)/2); order = np.argsort(np.abs(w)); wz = w[order[:k]]; wn = w[order[k:]]
    if (k and np.abs(wz).max() > 1e-6*max(1, np.abs(w).max())) or (len(wn) and np.abs(wn).min() < 1e-4): continue
    negS = int(np.sum(wn < 0))
    # beta on a complement of K = ker(M-1)
    U_, s_, Vt = np.linalg.svd(M-np.eye(2*n)); Kb = Vt[2*n-k:].T if k else np.zeros((2*n, 0)); Cb = Vt[:2*n-k].T
    beta = ((M-np.eye(2*n)) @ Cb).T @ J(n) @ Cb
    # well defined on the quotient: beta(u, K) = 0
    leak = np.abs(((M-np.eye(2*n)) @ Cb).T @ J(n) @ Kb).max() if k else 0.0
    db = np.linalg.det(beta); sv = np.linalg.svd(beta, compute_uv=False)
    if sv.min() < 1e-9*sv.max(): degenerate += 1
    pred = (-1)**(n-k) * (-1)**negS * np.sign(np.linalg.det(B))
    tot += 1; ok = (np.sign(db) == pred) and asym < 1e-6 and leak < 1e-6
    bad += (not ok); tab[(n, k)] = tab.get((n, k), 0)+1
print('random symplectic M with dim ker(M-1) = k:  %d cases, lemma violated in %d, beta degenerate on V/K in %d' % (tot, bad, degenerate))
print('cases by (n,k):', dict(sorted(tab.items())))
