#!/usr/bin/env python3
"""INTUITIONIST T024: second reading of Lemma P / Theorem M0 (SKEPTIC T022/T023), numerical side.

Every step of Lemma P that can be computed is computed on a real instance:
  f = V(z) = sum v_t z^t, v = Thue-Morse (sigma: 0->01, 1->10, k=2, m=1), alpha = z = 2^k/d^m, p = 2.
  (plus a k=3 constant-weight morphism as a second instance)
 (1) Functional equation f = A + B f(z^k) as power series; iterated form f(a^{k^n}) = (beta - A_n)/B_n
     checked 2-adically (beta = f(alpha) computed from the series) mod 2^NB.
 (2) Auxiliary E = sum_{i,j<=L} a_ij z^i f^j with ord E >= (L+1)^2-1: exact integer kernel; T and e_T found.
     Step 3 (ultrametric): v_2(E(alpha^{k^n})) == v_2(e_T) + T * v_2(alpha) * k^n EXACTLY, n = 0..3.
 (3) Step 4 (heights): h(A_n(alpha)), h(B_n(alpha)) exact rationals; h/k^n must stay bounded (c_1 indep. of L).
     Gives the explicit L beyond which step 5 contradicts degree D.
 (4) Conclusion, as evidence only: LLL search for an integer polynomial of degree <= 8 vanishing at
     x = Phi_11(TM) mod 2^N. Positive controls: sqrt(-7) in Z_2 and 5/7 are found at once.
 (5) Transfer: forward T_11 iteration of the 2-adic approximation of x reproduces TM; tails Phi(S^s v)=T^s Phi(v).
 (6) Necessity of B(alpha^{k^j}) != 0: a transcendental Mahler function with a rational value when B(alpha)=0.
"""
import math
from fractions import Fraction as Fr
from sympy import Matrix, ZZ, lcm
from sympy.polys.matrices import DomainMatrix

NB = 1600
MOD = 1 << NB

def v2(n):
    n = int(n)
    return (n & -n).bit_length() - 1 if n else 10**9

def fixed_point(s0, s1, n):
    w = [0]
    while len(w) < n:
        w = [c for e in w for c in (s0 if e == 0 else s1)]
    return w[:n]

def to2(fr):  # Fraction with odd denominator -> Z/2^NB
    return fr.numerator * pow(fr.denominator, -1, MOD) % MOD

def series_mul(a, b, n):
    out = [0] * n
    for i, ai in enumerate(a[:n]):
        if ai:
            for j, bj in enumerate(b[:n - i]):
                if bj: out[i + j] += ai * bj
    return out

def eval2(coeffs, w):  # sum c_t w^t mod 2^NB, w in Z/2^NB with v2(w)>=1
    s, p = 0, 1
    for c in coeffs:
        if p == 0: break
        s = (s + c * p) % MOD
        p = p * w % MOD
    return s

def height(fr):
    return math.log(max(abs(fr.numerator), abs(fr.denominator)))

def instance(name, s0, s1, d):
    k, m = len(s0), sum(s0)
    assert sum(s1) == m and s0[0] == 0
    alpha = Fr(2 ** k, d ** m)
    va = v2(2 ** k)  # = k
    NS = NB // va + 2
    v = fixed_point(s0, s1, NS)
    a0 = lambda Z: sum(Z ** r for r, e in enumerate(s0) if e)
    a1 = lambda Z: sum(Z ** r for r, e in enumerate(s1) if e)
    A = lambda Z: a0(Z) / (1 - Z ** k)
    B = lambda Z: a1(Z) - a0(Z)
    print(f"=== {name}, d={d}: k={k}, m={m}, alpha=2^{k}/{d}^{m}, |alpha|_2=2^-{k}, h(alpha)=log {d**m}")
    # (1) functional equation as series, and 2-adic iteration
    Vs = v
    lhs_ok = all(v[k * t + r] == (s1 if v[t] else s0)[r] for t in range(NS // k) for r in range(k))
    al = to2(alpha); beta = eval2(Vs, al)
    ok_it = True
    An, Bn = Fr(0), Fr(1)
    heights = []
    for n in range(0, 9):
        w = pow(al, k ** n, MOD)
        if n <= 4:
            direct = eval2(Vs, w)
            ok_it &= (direct * to2(Bn) - (beta - to2(An))) % MOD == 0
        heights.append((n, height(An) if An else 0.0, height(Bn)))
        an = alpha ** (k ** n)
        An = An + A(an) * Bn
        Bn = Bn * B(an)
        if Bn == 0: print("  B_n vanished!"); break
    print(f"  (1) v = sigma(v) on {NS} letters: {lhs_ok};  f(a^(k^n))*B_n(a) == beta - A_n(a) mod 2^{NB}, n<=4: {ok_it}")
    print("  (3) heights: n, h(A_n)/k^n, h(B_n)/k^n")
    for n, hA, hB in heights:
        print(f"      {n}  {hA / k**n:9.4f}  {hB / k**n:9.4f}")
    cA = heights[-1][1] / k ** heights[-1][0]; cB = heights[-1][2] / k ** heights[-1][0]
    # (2) auxiliary function, steps 1 and 3
    for L in (1, 2, 3):
        M = (L + 1) ** 2 - 1
        NE = NS
        pw = [[1] + [0] * (NE - 1)]
        for j in range(L): pw.append(series_mul(pw[-1], Vs, NE))
        cols = []
        for i in range(L + 1):
            for j in range(L + 1):
                cols.append([0] * i + pw[j][:NE - i])
        Mat = Matrix([[cols[c][r] for c in range(len(cols))] for r in range(M)])
        ker = Mat.nullspace()
        vec = ker[0]
        den = lcm([x.q for x in vec]); a = [int(x * den) for x in vec]
        E = [sum(a[c] * cols[c][r] for c in range(len(cols))) for r in range(NE)]
        T = next(t for t, e in enumerate(E) if e)
        eT = E[T]
        res = []
        for n in range(0, 4):
            w = pow(al, k ** n, MOD)
            vw = va * k ** n
            if T * vw + v2(eT) >= NB - 8: break
            g = eval2(E, w)
            res.append((n, v2(g), v2(eT) + T * vw))
        allok = all(x[1] == x[2] for x in res)
        print(f"  (2) L={L}: kernel dim {len(ker)}, ord E = T = {T} (>= M={M}), v2(e_T)={v2(eT)}; "
              f"v2(E(a^(k^n))) vs v2(e_T)+T*k*k^n: {res}  -> {'EXACT' if allok else 'MISMATCH'}")
    # step 5 made explicit: T log(1/|a|_p) <= D*L*(h(a)+c2), T >= L^2+2L  =>  contradiction once L+2 > D(h+c2)/log(1/|a|)
    c2 = cA + cB
    ha = math.log(d ** m); lo = k * math.log(2)
    print(f"  (3') c_2 ~ lim (h(A_n)+h(B_n))/k^n = {c2:.4f} (beta drops out as n->inf); "
          f"step 5 contradicts degree D once L+2 > D*{(ha + c2) / lo:.3f}")
    return v, beta, k, m

def lll_relation(x, N, Dmax, W=None):
    mod = 1 << N
    W = W or mod  # heavy weight: only true relations mod 2^N are short
    rows = []
    for i in range(Dmax + 1):
        r = [0] * (Dmax + 2); r[i] = 1; r[-1] = W * (pow(x, i, mod) % mod); rows.append(r)
    r = [0] * (Dmax + 2); r[-1] = W * mod; rows.append(r)
    red = DomainMatrix([[ZZ(c) for c in r] for r in rows], (Dmax + 2, Dmax + 2), ZZ).lll().to_Matrix()
    best = min((list(red.row(i)) for i in range(red.rows)), key=lambda r: max(abs(c) for c in r[:-1]) if r[-1] == 0 and any(r[:-1]) else 10**999)
    return best

if __name__ == "__main__":
    v, beta, k, m = instance("Thue-Morse", [0, 1], [1, 0], 11)
    instance("Thue-Morse", [0, 1], [1, 0], 3)
    instance("k=3 constant weight 001/010", [0, 0, 1], [0, 1, 0], 5)
    # (4) LLL evidence for transcendence of x = Phi_11(TM)
    d = 11; N = 400; modN = 1 << N
    di = pow(d, -1, modN); x = 0
    for t in range(N - 1, -1, -1):
        x = (2 * x) % modN if v[t] == 0 else ((2 * x - 1) * di) % modN
    print("(4) LLL: smallest integer polynomial of degree <= D with P(x) = 0 mod 2^400")
    for D in (1, 2, 4, 8):
        r = lll_relation(x, N, D)
        print(f"    D={D}: log2 max|coef| = {math.log2(max(abs(c) for c in r[:-1])):.1f}   (random-number heuristic N/(D+1) = {N/(D+1):.1f})")
    s7 = 1  # sqrt(-7) in Z_2 by Hensel on x^2+7 (x odd)
    for e in range(3, N + 2):
        if (s7 * s7 + 7) % (1 << (e + 1)): s7 += 1 << (e - 1)
    s7 %= modN
    assert (s7 * s7 + 7) % modN == 0
    r = lll_relation(s7, N, 4); print(f"    control sqrt(-7): relation {r[:-1]}")
    r = lll_relation(5 * pow(7, -1, modN) % modN, N, 4); print(f"    control 5/7    : relation {r[:-1]}")
    # (5) transfer: T_11 forward on x reproduces TM, and Phi(S^s v) = T^s Phi(v)
    y, ok = x, True
    for t in range(N - 8):
        bit = y & 1
        ok &= (bit == v[t])
        y = (y >> 1) if bit == 0 else ((d * y + 1) >> 1)
    print(f"(5) forward T_11 iteration of x mod 2^{N} reproduces TM for {N-8} steps: {ok}")
    # (6) B(alpha)=0: f = sum_n A(z^{k^n}) prod_{j<n} B(z^{k^j}) with p=3, alpha=3/2, B=2z-3, A=1, k=2.
    #     f is transcendental (lacunary-type Mahler function, not rational: coefficients unbounded growth pattern),
    #     yet f(3/2) = A(3/2) = 1 exactly: nonvanishing of B at alpha^{k^j} is genuinely needed.
    p3 = 3 ** 300
    a = 3 * pow(2, -1, p3) % p3
    val, prodB, Z = 0, 1, a
    for n in range(12):
        val = (val + prodB) % p3
        prodB = prodB * ((2 * Z - 3) % p3) % p3
        Z = Z * Z % p3
    print(f"(6) B(z)=2z-3, alpha=3/2 (|alpha|_3=1/3): f(alpha) == 1 mod 3^300: {val % p3 == 1}")
