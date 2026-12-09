"""INTUITIONIST T013 (a): the 'single-window Liouville game' behind HERETIC's Proposition B.

For a mechanical word u of slope alpha, intercept rho, and a multiplier d with l=log2 d, a window
[s, s+L) of period q (first block W with p ones) certifies rationality-collapse when
    F = L  -  H(W)  -  G(s)  > log2(b|x|) + O(log),
H(W) = max(q, p*l)  (height of the cycle point r_W: |D_W|, c_W ~ 2^{H}),
G(s) = max(0, m_s*l - s)  (real growth of the orbit before the window).
The ADVERSARY picks rho; the PROVER picks the window.  Value  B_N(rho) = max_{windows in [0,N)} F.
The method proves Theorem A for (alpha, d) iff  min_rho B_N(rho) -> infinity.
We report  v(N) = min_rho B_N(rho) / N  for growing N and a scan of kappa = alpha*l.
Also: the two-window value of Prop. B at its best level (HERETIC's scheme), for comparison.
usage: python3 intuitionist_T013_window_game.py
"""
import numpy as np, math, sys

def word(alpha, rho, N):
    k = np.arange(N+1)
    z = np.floor(k*alpha + rho)
    return (z[1:] - z[:-1]).astype(np.int8)

def best_margin(u, l, qmax=None):
    N = len(u); m = np.concatenate([[0], np.cumsum(u)])
    G = np.maximum(0.0, m*l - np.arange(N+1))
    best = -1e18
    qmax = qmax or N//2
    for q in range(1, qmax+1):
        eq = (u[:-q] == u[q:]).astype(np.int8)
        # maximal runs of ones in eq: start s, length r  -> window [s, s+r+q)
        d = np.diff(np.concatenate([[0], eq, [0]]))
        st = np.nonzero(d == 1)[0]; en = np.nonzero(d == -1)[0]
        if len(st) == 0: continue
        r = en - st; L = r + q
        p = m[st+q] - m[st]
        H = np.maximum(q, p*l)
        F = L - H - G[st]
        best = max(best, F.max())
    return best

def adversary(alpha, kappa, N, nrho=400, qmax=None, seed=0):
    l = kappa/alpha
    rhos = (np.arange(nrho) + 0.5)/nrho
    vals = np.array([best_margin(word(alpha, r, N), l, qmax) for r in rhos])
    i = vals.argmin()
    return vals.min(), rhos[i], np.median(vals)

if __name__ == "__main__":
    phi = (1+5**0.5)/2
    slopes = {"golden 1/phi^2": 1/phi**2, "theta=log3(2)": math.log(2)/math.log(3),
              "[0;1,5,1,1..]": 1/(1+1/(5+1/phi)), "[0;2,2,2..]": 2**0.5-1}
    Ns = [int(a) for a in (sys.argv[1:] or [400, 800, 1600])]
    for name, al in slopes.items():
        print(f"\n== slope {name} = {al:.6f}")
        for kappa in [1.3, 1.5, 1.585, 1.7, 1.8, 1.9, 2.0, 2.2, 2.5, 3.0]:
            row = []
            for N in Ns:
                v, r, med = adversary(al, kappa, N, nrho=200, qmax=N//2)
                row.append(v)
            print(f"kappa={kappa:5.3f}  min_rho B_N: " + "  ".join(f"N={N}:{v:8.1f}" for N, v in zip(Ns, row))
                  + "   slope/N(last two): %.4f" % ((row[-1]-row[-2])/(Ns[-1]-Ns[-2])))
        sys.stdout.flush()
