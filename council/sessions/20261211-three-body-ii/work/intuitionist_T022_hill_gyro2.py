"""INTUITIONIST T022.  Theorem P with a kernel, and the two steps of its proof, for Lagrangians with gyroscopic terms.

L2 = |xi'|^2/2 + <Q(t) xi, xi'> + <(R(t) + c) xi, xi>/2  on R^n, tau-periodic, Q(t) arbitrary (see intuitionist_T022_hill_gyro.py).
omega(u, v) = xi_u . pi_v - pi_u . xi_v,   beta(u, v) = omega((M - 1) u, v)  on V/K,  K = ker(M - 1),  k = dim K.

Part 1 (k = 0): the steps of the proof.   (a) sign det B(tau) = (-1)^(number of conjugate instants in (0, tau))
                                          (b) ind = #conj + neg S,  S = C + (D-1) B^{-1} (1-A)
Part 2 (k = 1): tune the constant c to a root of det(M_c - 1).  Claim:  sign det beta|_{V/K} = (-1)^(n - k + ind),
                ind = number of negative eigenvalues of the periodic second variation, the zero one excluded.
"""
import numpy as np, sys, os
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import intuitionist_T022_hill_gyro as g
rng = np.random.default_rng(2222); tau = g.tau

def mono(Q, R, n, dense=False):
    def f(t, y):
        Y = y.reshape(2*n, 2*n); xi, pi = Y[:n], Y[n:]; q = Q(t); v = pi - q@xi
        return np.concatenate([v, q.T@v + R(t)@xi]).ravel()
    s = solve_ivp(f, (0, tau), np.eye(2*n).ravel(), rtol=1e-11, atol=1e-12, method='DOP853', dense_output=dense)
    return (s.y[:, -1].reshape(2*n, 2*n), s.sol) if dense else s.y[:, -1].reshape(2*n, 2*n)

def part1(trials=40):
    ok_a = ok_b = tot = 0
    for trial in range(trials):
        n = int(rng.integers(1, 4)); amp = float(rng.choice([0.5, 0.9, 1.4, 2.0]))
        Q, R = g.make(n, amp); M, sol = mono(Q, R, n, dense=True)
        A, B, C, D = M[:n, :n], M[:n, n:], M[n:, :n], M[n:, n:]
        ts = np.linspace(1e-4, tau, 40001); dB = np.array([np.linalg.det(sol(t).reshape(2*n, 2*n)[:n, n:]) for t in ts])
        conj = int((dB[1:]*dB[:-1] < 0).sum())
        S = C + (D-np.eye(n))@np.linalg.solve(B, np.eye(n)-A); asym = np.abs(S-S.T).max()
        negS = int((np.linalg.eigvalsh((S+S.T)/2) < 0).sum())
        w = g.index(Q, R, n, 600); ind = int((w < 0).sum())
        if abs(dB[-1]) < 1e-6 or np.abs(w).min() < 1e-3 or np.abs(np.linalg.eigvalsh((S+S.T)/2)).min() < 1e-6: continue
        a = np.sign(dB[-1]) == (-1)**conj; b = ind == conj + negS; ok_a += a; ok_b += b; tot += 1
        print(f"  n={n} amp={amp}: #conj={conj} negS={negS} ind={ind} sign det B={np.sign(dB[-1]):+.0f} asym(S)={asym:.0e}  (a) {'OK' if a else 'FAIL'}  (b) {'OK' if b else 'FAIL'}")
    print(f"Part 1: (a) sign det B = (-1)^#conj on {ok_a} of {tot};  (b) ind = #conj + neg S on {ok_b} of {tot}\n", flush=True)

def part2(want=30):
    ok = tot = 0; seen = {}
    while tot < want:
        n = int(rng.integers(1, 4)); amp = float(rng.choice([0.3, 0.6, 1.0]))
        Q, R0 = g.make(n, amp)
        d = lambda c: np.linalg.det(mono(Q, lambda t: R0(t)+c*np.eye(n), n)-np.eye(2*n))
        cs = np.linspace(-2.5, 1.0, 36); ds = [d(c) for c in cs]
        br = [(cs[i], cs[i+1]) for i in range(len(cs)-1) if ds[i]*ds[i+1] < 0]
        if not br: continue
        lo, hi = br[int(rng.integers(len(br)))]; c = brentq(d, lo, hi, xtol=1e-13, rtol=1e-13)
        R = lambda t: R0(t)+c*np.eye(n); M = mono(Q, R, n)
        Om = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
        A = M-np.eye(2*n); U, sv, Vt = np.linalg.svd(A)
        if sv[-2] < 1e-4: continue                                   # kernel of dimension > 1: skip
        E = Vt[:-1].T; beta = (A@E).T@Om@E; sb = np.sign(np.linalg.det(beta))
        w1 = g.index(Q, R, n, 300); w2 = g.index(Q, R, n, 600)
        j = int(np.argmin(np.abs(w2))); z = w2[j]; rest = np.delete(w2, j)
        if abs(z) > 1e-3 or np.abs(rest).min() < 5e-3: continue
        ind = int((rest < 0).sum()); pred = (-1)**(n-1+ind); good = sb == pred; ok += good; tot += 1
        seen[(n, ind % 2)] = seen.get((n, ind % 2), 0)+1
        print(f"  n={n} c={c:+.6f}: sing. values of M-1: ...{sv[-2]:.2e}, {sv[-1]:.1e}; zero eigenvalue of the Hessian {z:+.1e}; ind={ind}; sign det beta={sb:+.0f}; (-1)^(n-1+ind)={pred:+d} {'OK' if good else 'FAIL'}", flush=True)
    print(f"Part 2 (k = 1): {ok} of {tot} agree;  cases by (n, parity of ind): {seen}")

if __name__ == "__main__":
    part1(); part2()
