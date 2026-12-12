"""C3: check Theorem L's finite-N inequality (Architect T009 section 3) against the exact chain.

Model: generation 0 = N females + M males (r = M/N).  Every female has mother uniform in the N
females and father uniform in the M males of the previous generation; every male has a mother only.
For an ancestor a at depth t, S_k = (s_F, s_M) = numbers of its female / male descendants in
generation t-k.  Exact kernel: F' ~ Bin(N, p_F), p_F = 1-(1-s_F/N)(1-s_M/M); M' ~ Bin(M, s_F/N), independent.
Theorem L (per individual): P_a(Z_t = (N,M)) <= exp(1 - c0 S_full phi^{-t}),
S_full = N phi min(1, r phi), c0 = 1 - phi/2.   Union over the N+M individuals at depth t gives the (N+M) factor.
Also checks the one-step MGF domination  E[e^{th S'}|s] <= exp(phi (e^th -1) S)  exactly on every state.
"""
import itertools, sys, numpy as np
from scipy.stats import binom

phi = (1 + 5 ** 0.5) / 2
c0 = 1 - phi / 2

def weights(N, M):
    r = M / N
    h = np.array([1.0, 1.0 / (r * phi)])
    w = h / h.max()
    return w

def kernel_step(P, N, M):
    """P[sF,sM] distribution -> next distribution on (F',M')."""
    sF = np.arange(N + 1)[:, None]
    sM = np.arange(M + 1)[None, :]
    pF = 1 - (1 - sF / N) * (1 - sM / M)              # (N+1, M+1)
    Fgrid = np.arange(N + 1)
    # Q[sF, F'] = sum_sM P[sF,sM] Bin(F'; N, pF[sF,sM])
    Q = np.zeros((N + 1, N + 1))
    for a in range(N + 1):
        B = binom.pmf(Fgrid[None, :], N, pF[a, :][:, None])      # (M+1, N+1)
        Q[a] = P[a] @ B
    # R[sF, M'] = Bin(M'; M, sF/N)
    Mgrid = np.arange(M + 1)
    R = binom.pmf(Mgrid[None, :], M, (np.arange(N + 1) / N)[:, None])  # (N+1, M+1)
    return Q.T @ R                                                # (F', M')

def run(N, M, sex, T):
    P = np.zeros((N + 1, M + 1))
    if sex == 'F': P[1, 0] = 1.0
    else: P[0, 1] = 1.0
    out = [P[N, M]]
    for t in range(T):
        P = kernel_step(P, N, M)
        out.append(P[N, M])
    return np.array(out)

def brute(N, M, sex, T):
    """Enumerate all pedigrees (layers) and count those where the ancestor of sex covers everyone at depth T."""
    females = [(m, f) for m in range(N) for f in range(M)]
    layers = list(itertools.product(itertools.product(range(N), range(M)) if False else females, repeat=N))
    # male: mother only
    layers = [(fem, mal) for fem in itertools.product(females, repeat=N) for mal in itertools.product(range(N), repeat=M)]
    def step(S, layer):
        fem, mal = layer
        SF, SM = S
        nF = frozenset(i for i, (m, f) in enumerate(fem) if m in SF or f in SM)
        nM = frozenset(j for j, m in enumerate(mal) if m in SF)
        return (nF, nM)
    start = (frozenset([0]), frozenset()) if sex == 'F' else (frozenset(), frozenset([0]))
    probs = [1.0 if (len(start[0]), len(start[1])) == (N, M) else 0.0]
    cur = {start: 1}
    for t in range(T):
        new = {}
        for S, c in cur.items():
            for L in layers:
                S2 = step(S, L)
                new[S2] = new.get(S2, 0) + c
        cur = new
        tot = len(layers) ** (t + 1)
        probs.append(sum(c for S, c in cur.items() if len(S[0]) == N and len(S[1]) == M) / tot)
    return probs

if __name__ == '__main__':
    print('phi=%.6f c0=%.6f' % (phi, c0))
    # 1. brute-force validation of the kernel
    for (N, M, T) in [(2, 1, 3), (2, 2, 2), (3, 1, 2)]:
        for sex in 'FM':
            a = run(N, M, sex, T); b = brute(N, M, sex, T)
            print('brute vs DP N=%d M=%d %s: maxabs diff %.2e' % (N, M, sex, np.max(np.abs(a - np.array(b)))))
    # 2. MGF domination, exact on all states
    worst = -1e9
    for (N, M) in [(4, 1), (4, 4), (4, 16), (8, 2), (12, 12), (20, 80), (40, 10), (60, 60)]:
        w = weights(N, M)
        for th in [0.01, 0.1, 0.5, 1.0, 2.0, 4.0]:
            for sF in range(N + 1):
                for sM in range(M + 1):
                    pF = 1 - (1 - sF / N) * (1 - sM / M)
                    lhs = N * np.log1p(pF * (np.exp(th * w[0]) - 1)) + M * np.log1p(sF / N * (np.exp(th * w[1]) - 1))
                    rhs = phi * (np.exp(th) - 1) * (w[0] * sF + w[1] * sM)
                    worst = max(worst, lhs - rhs)
    print('MGF domination: max (log LHS - log RHS) over all states/theta = %.3e  (must be <= 0)' % worst)
    # 3. Theorem L per individual
    r_list = [0.25, 1.0, 4.0]
    Ns = [4, 8, 12, 16, 20, 24, 32, 40, 60, 80, 100, 120, 160, 200]
    print('\n r      N     M  sex   Sfull   max_t [lnP - (1 - c0 S phi^-t)]  at t   t_where_bound<1   t_where_P=1/2   slack(gen)')
    viol = 0
    for r in r_list:
        for N in Ns:
            M = int(round(r * N))
            if M < 1: continue
            Sfull = N * phi * min(1, r * phi)
            Sdirect = weights(N, M)[0] * N + weights(N, M)[1] * M
            assert abs(Sfull - Sdirect) < 1e-9 * Sfull
            Tmax = int(np.log(N * (1 + r)) / np.log(phi) * 1.6) + 12
            for sex in 'FM':
                P = run(N, M, sex, Tmax)
                t = np.arange(Tmax + 1)
                with np.errstate(divide='ignore'):
                    lnP = np.log(P)
                bound = 1 - c0 * Sfull * phi ** (-t.astype(float))
                diff = lnP - bound
                ok = np.isfinite(diff)
                i = np.argmax(np.where(ok, diff, -1e18))
                tb = int(np.argmax(bound > 0)) if (bound > 0).any() else -1   # first t with bound > 0 i.e. exp(bound)>1 : nontrivial before
                # first t at which the bound exceeds 1 (becomes vacuous): exponent >= 0
                tv = int(np.argmax(bound >= 0))
                th = int(np.argmax(P >= 0.5)) if (P >= 0.5).any() else -1
                if diff[i] > 1e-12: viol += 1
                print('%5.2f %4d %5d  %s  %8.2f   %10.3f   t=%2d   vacuous from t=%2d   P>=1/2 at t=%2d   %+d' % (r, N, M, sex, Sfull, diff[i], i, tv, th, th - tv))
    print('\nviolations of Theorem L (per-individual form):', viol)
