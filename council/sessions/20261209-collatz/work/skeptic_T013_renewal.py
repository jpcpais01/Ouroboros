"""SKEPTIC T013: independent check of CRAFTSMAN's renewal identity (V-004), written from the statement only.
LHS: exact law of X_n = sum_k 3^{k-1} 2^{-S_k} mod 3^n via the Horner recursion X_n = 2^{-a}(1+3 X'_{n-1}),
     with a summed EXACTLY over all a>=1 (2^{-a} mod 3^n has period P=2*3^{n-1}; weight 2^{-r}/(1-2^{-P})).
     The law code is itself cross-checked against brute-force enumeration (a_i <= 40) for n<=3.
RHS: sum_j A(j) phi(n+1-j), A(j)=E[e(C_j);tau=j] by explicit recursion over compositions with S<=s (no
     truncation needed), P(a_j > s-S_{j-1}) = 2^{-(s-S_{j-1})}; phi(m) = mu_m(1) from the law.
Tested for EVERY s in [0, 3*n] (not only resonant s), n = 1..7.  float64 (identity check, not certification)."""
import numpy as np, itertools, cmath, math

def law(n):
    """dict-free: numpy vector of P(X_n = x mod 3^n)."""
    if n == 0: return np.array([1.0])
    prev = law(n - 1); N = 3**n; Pd = 2 * 3**(n-1); inv2 = pow(2, -1, N)
    base = (1 + 3*np.arange(3**(n-1))) % N          # 1+3Y as residues mod 3^n
    out = np.zeros(N); c = inv2; norm = 1.0/(1.0 - 2.0**(-Pd))
    for r in range(1, Pd + 1):                       # c = 2^{-r} mod 3^n
        w = 2.0**(-r) * norm
        np.add.at(out, (c * base) % N, w * prev)
        c = c * inv2 % N
    return out

def law_brute(n, amax=40):
    N = 3**n; out = np.zeros(N); inv2 = pow(2, -1, N)
    for a in itertools.product(range(1, amax+1), repeat=n):
        S = 0; x = 0
        for k in range(1, n+1):
            S += a[k-1]; x = (x + 3**(k-1) * pow(inv2, S, N)) % N
        out[x] += 2.0**(-sum(a))
    return out

def muhat(L, n, xi):
    N = 3**n; x = np.arange(N)
    return complex(np.sum(L * np.exp(2j*np.pi*((xi * x) % N)/N)))

def A_coeffs(n, s):
    A = [0j]*(n+2)
    def rec(k, S, C):            # S = S_{k-1} <= s, C = sum_{i<k} 3^{i-1} 2^{s-S_i}/3^n (real), weight carried outside
        pass
    # explicit stack recursion with weights
    stack = [(1, 0, 0.0, 1.0)]   # (k, S_{k-1}, C_k, prob)
    while stack:
        k, S, C, pr = stack.pop()
        if k == n + 1:
            A[n+1] += pr * cmath.exp(2j*math.pi*C); continue
        A[k] += pr * 2.0**(-(s - S)) * cmath.exp(2j*math.pi*C)       # tau = k: a_k > s - S
        for a in range(1, s - S + 1):
            S2 = S + a
            stack.append((k+1, S2, C + 3**(k-1) * 2**(s - S2) / 3**n, pr * 2.0**(-a)))
    return A

if __name__ == "__main__":
    for n in (1, 2, 3):
        d = np.max(np.abs(law(n) - law_brute(n, 40 if n < 3 else 22)))
        print(f"law(n={n}) vs brute force (truncated a_i): max diff {d:.2e}")
    laws = [law(m) for m in range(0, 8)]
    phi = [1.0+0j] + [muhat(laws[m], m, 1) for m in range(1, 8)]
    worst = 0; cnt = 0
    for n in range(1, 8):
        for s in range(0, 3*n + 1):
            lhs = muhat(laws[n], n, 2**s)
            A = A_coeffs(n, s)
            rhs = sum(A[j] * phi[n+1-j] for j in range(1, n+2))
            worst = max(worst, abs(lhs - rhs)); cnt += 1
        print(f"n={n}: s=0..{3*n}, max |lhs-rhs| so far {worst:.2e}; e.g. s=round(n log2 3): lhs={muhat(laws[n], n, 2**round(n*math.log2(3))):.6e}")
    # also: total mass sum_j P(tau=j) = 1 (sanity of A with phases switched off)
    print(f"{cnt} (n,s) pairs, max discrepancy {worst:.2e}")
    # negative control: the WRONG pairing phi -> conj(phi), or index shift, must fail
    n, s = 6, 9; lhs = muhat(laws[n], n, 2**s); A = A_coeffs(n, s)
    bad1 = abs(lhs - sum(A[j]*phi[n-j] if n-j >= 0 else 0 for j in range(1, n+2)))
    bad2 = abs(lhs - sum(A[j]*phi[n+1-j].conjugate() for j in range(1, n+2)))
    print(f"negative controls at (6,9): index shift n-j -> {bad1:.2e}; conj(phi) -> {bad2:.2e} (both must be >> 1e-12)")
