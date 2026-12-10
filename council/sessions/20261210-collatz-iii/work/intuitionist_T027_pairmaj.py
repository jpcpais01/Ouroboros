# Pair-majorant B_m vs exact |Phi_m|  (INTUITIONIST T027)
# Phi_m[k] = E e(2^k X / 3^m), X = sum_{k>=1} 3^{k-1} 2^{-A_k}; indexed by unit xi = 2^k mod 3^m.
# Exact:   Phi_m[k] = sum_a 2^{-a} e(P_m[k-a]) Phi_{m-1}[k-a]
# Majorant B_m[k] = sum_{n>=2} 2^{-n} |sum_{s=1}^{n-1} e(P_m[k-s])| B_{m-2}[k-n]  (+ rigorous tail),
#   B_0 = 1, B_1 = |Phi_1|.  Lemma: |Phi_m| <= B_m pointwise.
import numpy as np, sys
NA = 64
def pos(m):
    N = 2*3**(m-1); M = 3**m
    p = np.empty(N, dtype=np.int64); v = 1
    for k in range(N): p[k] = v; v = (2*v) % M
    return p / M
Mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 13
Phi = {0: np.ones(1, complex)}; B = {0: np.ones(1)}
tailB = sum((n-1)*2.0**-n for n in range(NA+1, 400))
for m in range(1, Mmax+1):
    N = 2*3**(m-1); P = pos(m); E = np.exp(2j*np.pi*P)
    prev = Phi[m-1]; Np = len(prev)
    k = np.arange(N)
    out = np.zeros(N, complex)
    for a in range(1, NA+1):
        out += 2.0**-a * E[(k-a) % N] * prev[(k-a) % Np]
    Phi[m] = out
    if m == 1:
        B[1] = np.abs(out)
    else:
        pb = B[m-2]; Nb = len(pb)
        S = np.zeros(N, complex); Bm = np.zeros(N)
        for n in range(2, NA+1):
            S += E[(k-(n-1)) % N]          # S = sum_{s=1}^{n-1} e(P[k-s])
            Bm += 2.0**-n * np.abs(S) * pb[(k-n) % Nb]
        B[m] = Bm + tailB
    a1 = np.abs(Phi[m]); i1 = int(np.argmax(a1)); i2 = int(np.argmax(B[m]))
    ok = np.all(a1 <= B[m] + 1e-12)
    print(f"m={m:2d} sup|Phi|={a1.max():.5e} argk={i1:4d}  sup B={B[m].max():.5e} argk={i2:4d}  "
          f"B/|Phi| at sup: {B[m].max()/a1.max():6.2f}  |Phi|<=B everywhere: {ok}", flush=True)
    if m >= 3: Phi.pop(m-2, None)
    if m >= 4: B.pop(m-3, None)
