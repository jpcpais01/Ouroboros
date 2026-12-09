"""CRAFTSMAN, LINE B (2): the exact renewal factorization of the resonant Fourier coefficients.

IDENTITY (proof in the turn).  tau = tau_s := min{k : S_k > s}.  For every n >= 1 and s >= 0:
    mu^_n(2^s) = sum_{j=1}^{n+1} A_{n,s}(j) * phi(n+1-j),          phi(m) := mu^_m(1),  phi(0) := 1,
    A_{n,s}(j) := E[ e(C_j) ; tau = j ]  (j <= n),   A_{n,s}(n+1) := E[ e(C_{n+1}) ; tau > n ],
    C_j := sum_{k<j} 3^{k-1} 2^{s-S_k} / 3^n   (an honest positive real number: S_k <= s for k < tau).
Here we check it numerically in ball arithmetic (independent DPs for the three ingredients), and study
phi(m) (the 'dual 2-adic' tail) and the j-profile of the sum.
"""
import sys, math
from flint import arb, acb, fmpq, ctx
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from craftsman_T010_certify import mu_ball, U_of

ctx.prec = 320
HALF = arb(fmpq(1, 2))

def ephase(p, q):
    sn, cs = arb.sin_cos_pi_fmpq(fmpq(2*p, q)); return acb(cs, sn)

def phi_table(mmax):
    return [acb(1)] + [mu_ball(m, 0) for m in range(1, mmax+1)]

def A_coeffs(n, s):
    """A_{n,s}(j), j=1..n+1, by DP over (k, S_k) restricted to S_k <= s (exact, finite: no truncation)."""
    N = 3**n
    # P[t] = E[e(C_{k+1}); S_1..S_k <= s, S_k = t]  (C_{k+1} = sum_{i<=k} ...)
    A = [acb(0)]*(n+2)
    P = {0: acb(1)}                      # k = 0: S_0 = 0
    for k in range(1, n+1):
        # step k: a_k ~ Geom; if S_{k-1}+a_k > s then tau = k (stop); else new state with phase
        newP = {}
        stop = acb(0)
        for t, v in P.items():
            # P(a > s-t) = 2^{-(s-t)}
            stop += v * arb(fmpq(1, 2**(s-t)))
            for a in range(1, s-t+1):
                u = t + a
                w = v * arb(fmpq(1, 2**a)) * ephase(3**(k-1) * 2**(s-u), N)
                newP[u] = newP.get(u, acb(0)) + w
        A[k] = stop
        P = newP
    tot = acb(0)
    for v in P.values(): tot += v
    A[n+1] = tot
    return A

if __name__ == "__main__":
    import json
    # 1. phi(m) table
    MM = int(sys.argv[1]) if len(sys.argv) > 1 else 160
    phi = phi_table(MM)
    print("m   |phi(m)|        arg/2pi    |phi(m)|/|phi(m-1)|")
    for m in range(1, MM+1):
        r = abs(phi[m]); ar = float(acb.arg(phi[m]).mid())/(2*math.pi)
        rr = float((r/abs(phi[m-1])).mid())
        if m <= 30 or m % 10 == 0:
            print(f"{m:3d}  {float(r.mid()):.6e}  {ar:+.4f}   {rr:.4f}")
    json.dump({m: [float(phi[m].real.mid()), float(phi[m].imag.mid())] for m in range(MM+1)},
              open(__file__.replace('.py', '_phi.json'), 'w'))
    # 2. identity check
    for n, s in [(5, 5), (10, 12), (15, 18), (20, 25), (30, 41), (40, 57), (60, 88)]:
        A = A_coeffs(n, s)
        rhs = acb(0)
        for j in range(1, n+2): rhs += A[j]*phi[n+1-j]
        lhs = mu_ball(n, s)
        print(f"n={n:3d} s={s:3d}  lhs={complex(lhs.real.mid(), lhs.imag.mid()):.10e}  |lhs-rhs|={float(abs(lhs-rhs).mid()):.2e}"
              f"   (rhs ball rad {float(abs(rhs).rad()):.1e})")
