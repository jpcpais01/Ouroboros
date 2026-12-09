"""SCHOLAR, opening round. Exact characteristic function of Tao's Syracuse random variable
Syrac(Z/3^n) = sum_{j=1}^n 3^{j-1} 2^{-a_[1,j]} mod 3^n, a_i iid Geom(2) (P(a=k)=2^-k, k>=1).
Recursion (Horner): S_n = 2^{-a}(1 + 3 S'_{n-1}), so
  phi_n(xi) = sum_{a>=1} 2^{-a} e(xi*2^{-a}/3^n) * phi_{n-1}(xi*2^{-a} mod 3^{n-1}),
with e(t)=exp(-2 pi i t) (sign immaterial for |phi|). a is summed exactly using the period
L=2*3^{n-1} of 2^{-a} mod 3^n: weight of residue class r (1<=r<=L) is 2^{-r}/(1-2^{-L}).
Truncation at a<=AMAX (tail 2^-AMAX) when L is large.
Reports M(n) = max_{3 not | xi} |phi_n(xi)| and the ratio M(n)/M(n-1).
"""
import numpy as np
AMAX = 64
def run(N):
    phi = {0: np.array([1.0+0j])}
    out = []
    for n in range(1, N+1):
        q = 3**n; qp = 3**(n-1)
        xi = np.arange(q, dtype=np.int64)
        inv2 = pow(2, -1, q)
        L = 2*qp
        res = np.zeros(q, dtype=complex)
        m = 1
        amax = min(AMAX, L)
        for a in range(1, amax+1):
            m = (m*inv2) % q                       # 2^{-a} mod 3^n
            w = 2.0**(-a)
            if amax == L: w = w/(1-2.0**(-L))
            t = (xi*m) % q
            res += w*np.exp(-2j*np.pi*t/q)*phi[n-1][t % qp]
        phi[n] = res
        mask = (xi % 3) != 0
        absr = np.where(mask, np.abs(res), -1.0)
        k = int(absr.argmax()); M = absr[k]
        if n >= 2: del phi[n-2]
        out.append((n, M))
        prev = out[-2][1] if len(out) > 1 else None
        print(f"n={n:2d}  argmax xi={k} (= -{q-k} mod 3^n)  max_(3∤xi)|phi_n| = {M:.6e}" + (f"   ratio = {M/prev:.4f}" if prev else ""), flush=True)
    return out
if __name__ == "__main__":
    import sys
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 12)
