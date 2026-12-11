"""INTUITIONIST T022.  Hill parity for Lagrangians WITH a term linear in the velocity (what the rotating frame produces).

Random tau-periodic quadratic Lagrangian on R^n:   L2 = |xi'|^2/2 + <Q(t) xi, xi'> + <R(t) xi, xi>/2 ,
Q(t) an arbitrary n x n matrix (not antisymmetric, not constant), R(t) symmetric.  Legendre-convex.
Hamiltonian form: pi = xi' + Q xi,   xi' = pi - Q xi,   pi' = Q^T (pi - Q xi) + R xi.   M = monodromy over [0, tau].
Claim (Theorem P of the turn, case k = 0):   sign det(M - 1) = (-1)^(n + ind),
ind = number of negative eigenvalues of the second variation on tau-periodic loops (midpoint discretisation, N and 2N).
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
rng = np.random.default_rng(22)
tau = 2*np.pi

def make(n, amp):
    cq = rng.normal(size=(3, n, n))*amp; cr = rng.normal(size=(3, n, n))*amp
    def Q(t): return cq[0] + cq[1]*np.cos(t) + cq[2]*np.sin(2*t)
    def R(t):
        r = cr[0] + cr[1]*np.sin(t) + cr[2]*np.cos(2*t); return r + r.T
    return Q, R

def monodromy(Q, R, n):
    def f(t, y):
        Y = y.reshape(2*n, 2*n); xi, pi = Y[:n], Y[n:]; q = Q(t); v = pi - q@xi
        return np.concatenate([v, q.T@v + R(t)@xi]).ravel()
    s = solve_ivp(f, (0, tau), np.eye(2*n).ravel(), rtol=1e-11, atol=1e-12, method='DOP853')
    return s.y[:, -1].reshape(2*n, 2*n)

def index(Q, R, n, N):
    h = tau/N; H = np.zeros((n*N, n*N)); I = np.eye(n)
    for k in range(N):
        k1 = (k+1) % N; t = (k+0.5)*h; q = Q(t); r = R(t)
        # xi' ~ (x1-x0)/h, xi ~ (x1+x0)/2 ; quadratic form h*[ |d|^2/2 + <Q xbar, d> + <R xbar, xbar>/2 ] in (x0, x1)
        D = np.hstack([-I, I])/h; A = np.hstack([I, I])/2
        blk = h*(D.T@D + D.T@q@A + A.T@q.T@D + A.T@r@A)     # Hessian of twice that form / 2
        idx = np.r_[n*k:n*k+n, n*k1:n*k1+n]
        H[np.ix_(idx, idx)] += blk
    w = eigh(H, eigvals_only=True)/h
    return w

if __name__ == "__main__":
    ok = tot = 0; seen = {}
    for trial in range(60):
        n = int(rng.integers(1, 4)); amp = float(rng.choice([0.2, 0.5, 0.9, 1.4]))
        Q, R = make(n, amp)
        M = monodromy(Q, R, n); d = np.linalg.det(M-np.eye(2*n))
        J0 = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
        sympl = abs(M.T@J0@M-J0).max()
        w1 = index(Q, R, n, 300); w2 = index(Q, R, n, 600)
        i1 = int((w1 < 0).sum()); i2 = int((w2 < 0).sum())
        gap = np.abs(w2).min()
        if i1 != i2 or gap < 1e-3 or abs(d) < 1e-6:
            print(f"trial {trial}: skipped (index {i1}/{i2}, smallest |ev| {gap:.1e}, det {d:.1e})"); continue
        pred = (-1)**(n+i2); good = (np.sign(d) == pred); ok += good; tot += 1
        seen[(n, i2 % 2)] = seen.get((n, i2 % 2), 0) + 1
        print(f"trial {trial}: n={n} amp={amp} ind={i2} det(M-1)={d:+.4e} (-1)^(n+ind)={pred:+d} sympl={sympl:.0e} {'OK' if good else 'FAIL'}")
    print(f"\nHill parity with gyroscopic terms: {ok} of {tot} agree;  cases by (n, parity of ind): {seen}")
