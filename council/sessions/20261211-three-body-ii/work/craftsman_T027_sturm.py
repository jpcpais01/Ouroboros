"""CRAFTSMAN T027: Morse index on loops twisted by R_theta WITHOUT the monodromy and without dense eigenvalue problems:
INERTIA COUNT (block LDL^T, Sylvester) of the Hessian of the discretised action  H - sigma W  on the regularised integrator's own
time grid (block tridiagonal + one periodic corner carrying R_theta; node 0 is eliminated last as a border).
   N(sigma) = #{eigenvalues of the Jacobi operator (in L^2(dt)) below sigma}.
The index is N(0^-) once the two symmetry zero modes are located: they move to 0 like h^2 under refinement, the genuine eigenvalues converge.
Works for orbits with close approaches (grid of 10^4 nodes costs a second).   functions: counts(x12, T, theta, m, h0, sigmas)"""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T018_morse as MO
def grid(x0, m, T, h0, sub=1):
    t, B, xe, M = MO.flowtraj(x0, m, T, h0); tk = np.concatenate([[0.0], t[:-1]])
    if sub > 1:                                                         # subdivide every step
        tt = np.concatenate([tk, [T]]); tk = np.concatenate([np.linspace(tt[i], tt[i+1], sub, endpoint=False) for i in range(len(tt)-1)])
    N = len(tk); Q = np.zeros((N, 6)); x = np.array(x0, float); tc = 0.0
    for k in range(N):                                                  # positions with the regularised integrator, node to node
        if tk[k] > tc: x = L3.flowvar(x, m, tk[k]-tc, h0)[0]; tc = tk[k]
        Q[k] = x[:6]
    return tk, Q
def blocks(tk, Q, T, theta, m):
    N = len(tk); hk = np.diff(np.concatenate([tk, [T]])); w = 0.5*(hk+np.roll(hk, 1)); P = MO.relbasis(m)
    Kd = P.T@np.diag(np.repeat(m, 2))@P; Rp = P.T@np.kron(np.eye(3), L3.rot2(theta))@P
    A = np.zeros((N, 4, 4))
    for k in range(N):
        qk = Q[k].reshape(3, 2); U2 = np.zeros((6, 6))
        for i in range(3):
            for j in range(i+1, 3):
                d = qk[j]-qk[i]; r = np.sqrt(d@d); G = m[i]*m[j]*(3*np.outer(d, d)/r**5-np.eye(2)/r**3)
                for (a, sa) in ((i, -1), (j, 1)):
                    for (b, sb) in ((i, -1), (j, 1)): U2[2*a:2*a+2, 2*b:2*b+2] += sa*sb*G
        A[k] = Kd/hk[k]+Kd/hk[k-1]+w[k]*P.T@U2@P
    return A, hk, w, Kd, Rp
def count(A, hk, w, Kd, Rp, sigma):
    N = len(hk); neg = 0; I4 = np.eye(4)
    D = A[1]-sigma*w[1]*I4; Y = -Kd/hk[0]                              # Y_1 = (C^T)_1 = H[1,0]
    S0 = A[0]-sigma*w[0]*I4
    for k in range(1, N):
        if k > 1:
            Bk = -Kd/hk[k-1]; Lk = Bk@Dinv                             # L_{k,k-1} = H[k,k-1] D_{k-1}^{-1}
            D = A[k]-sigma*w[k]*I4-Lk@Bk.T; Y = -Lk@Y
            if k == N-1: Y = Y+(-Kd@Rp/hk[N-1])                        # (C^T)_{N-1} = H[N-1,0]
        Dinv = np.linalg.inv(D); neg += int(np.sum(np.linalg.eigvalsh(0.5*(D+D.T)) < 0)); S0 = S0-Y.T@Dinv@Y
    return neg+int(np.sum(np.linalg.eigvalsh(0.5*(S0+S0.T)) < 0))
def counts(x0, T, theta, m, h0, sigmas, sub=1):
    tk, Q = grid(x0, m, T, h0, sub); bl = blocks(tk, Q, T, theta, m)
    return len(tk), [count(*bl, s) for s in sigmas]
def eigs_near_zero(x0, T, theta, m, h0, lo=-0.3, hi=0.05, sub=1, tol=1e-7):
    """all eigenvalues in (lo, hi) by bisection on the counting function"""
    tk, Q = grid(x0, m, T, h0, sub); bl = blocks(tk, Q, T, theta, m); f = lambda s: count(*bl, s)
    out = []
    def rec(a, fa, b, fb):
        if fb == fa: return
        if b-a < tol: out.extend([0.5*(a+b)]*(fb-fa)); return
        c = 0.5*(a+b); fc = f(c); rec(a, fa, c, fc); rec(c, fc, b, fb)
    flo = f(lo); rec(lo, flo, hi, f(hi)); return len(tk), flo, out
if __name__ == '__main__':
    m = np.ones(3)
    for name, (vx, vy, T) in {'eight': (0.34711688811892693824, 0.53272494538803022926, 6.3259139829262116776),
                              'D-023': (0.33940741199085883468, 0.53618497815142346877, 6.2908187650759827243)}.items():
        x = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy])
        for h0, sub in ((0.01, 1), (0.01, 2), (0.01, 4)):
            N, below, ev = eigs_near_zero(x, T, 0.0, m, h0, sub=sub)
            print(f"{name}: grid N={N}: {below} eigenvalues below -0.3; in (-0.3, 0.05):", np.array2string(np.array(ev), precision=6), flush=True)
