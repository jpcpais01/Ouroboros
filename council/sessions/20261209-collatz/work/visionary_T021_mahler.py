#!/usr/bin/env python3
"""VISIONARY T021: Mahler reduction of the Collatz conjugacy Phi_d(v) for k-uniform binary morphisms.

Phi_d(v) = the unique x in Z_2 whose T_d-parity word is v  (T_d(x)=x/2 or (dx+1)/2).
Formula (Terras/BL):  x = - sum_i 2^{k_i} d^{-(i+1)}   (2-adic), k_i = position of the i-th one.

Claim (proven, algebra): if v = sigma(v) with sigma k-uniform and |sigma(0)|_1=|sigma(1)|_1=m
(constant weight, delta=m1-m0=0), then
     x = -g0/(1-z) - (g1-g0) * V(z),    z = 2^k/d^m,  V(z)=sum_t v_t z^t,
     g_e = sum_{r: sigma(e)_r=1} 2^r d^{-(n_e(r)+1)}     (n_e(r) = #ones in sigma(e)[0,r)).
and V satisfies the order-1 Mahler equation V(z)=a0(z)/(1-z^k)+(a1(z)-a0(z))V(z^k).

Claim (proven, algebra): if delta=+1 the same block decomposition gives a 2x2 linear Mahler
system in ONE variable X with the twisted map X -> X^k/d^{m0}; delta=-1 reduces to +1 via sigma^2.

Checks below: (A) the identity mod 2^NB (exact rationals) for several words and d;
(B) the Mahler functional equation for V at z mod 2^NB; (C) the same identity in R when z<1
(expanding words) -- the same rational function of V(z) in both completions; (D) the delta=+1
system for period-doubling (via sigma^2) mod 2^NB.
"""
from fractions import Fraction
import mpmath as mp

NB = 600            # 2-adic precision in bits
MOD = 1 << NB

def fixed_point(s0, s1, a, n):
    sig = {0: s0, 1: s1}
    w = [a]
    while len(w) < n:
        w = [c for e in w for c in sig[e]]
        assert w[0] == a
    return w[:n]

def inv2(x, mod=MOD):       # inverse of an odd integer mod 2^NB
    return pow(x, -1, mod)

def frac_mod(fr):           # Fraction with odd denominator -> residue mod 2^NB
    assert fr.denominator % 2 == 1
    return (fr.numerator * inv2(fr.denominator)) % MOD

def phi_2adic(v, d):
    """x mod 2^NB from x = -sum 2^{k_i} d^{-(i+1)} (terms with k_i>=NB vanish)."""
    s = 0
    i = 0
    dinv = inv2(d)
    for k, e in enumerate(v[:NB]):
        if e:
            s = (s + pow(2, k, MOD) * pow(dinv, i + 1, MOD)) % MOD
            i += 1
    return (-s) % MOD

def check_parity(x, v, d, L=NB - 10):
    """Independent check: iterate T_d on x mod 2^NB (exact for L<NB steps) and compare parities."""
    y, mod = x, MOD
    for t in range(L):
        if (y & 1) != v[t]:
            return t
        if y & 1:
            y = (d * y + 1) // 2
        else:
            y //= 2
        mod >>= 1
        y %= mod
    return None

def gvals(s, d):
    g, n = Fraction(0), 0
    for r, c in enumerate(s):
        if c:
            g += Fraction(2 ** r, d ** (n + 1)); n += 1
    return g

def mahler_constant_weight(s0, s1, a, d):
    k, m = len(s0), sum(s0)
    assert len(s1) == k and sum(s1) == m
    v = fixed_point(s0, s1, a, 4 * NB)
    x = phi_2adic(v, d)
    bad = check_parity(x, v, d)
    z = Fraction(2 ** k, d ** m)
    zm = frac_mod(z)
    # V(z) mod 2^NB: terms z^t with t*k >= NB vanish
    Vz = 0
    zp = 1
    for t in range(NB // k + 2):
        if v[t]:
            Vz = (Vz + zp) % MOD
        zp = zp * zm % MOD
    g0, g1 = gvals(s0, d), gvals(s1, d)
    # careful: 1-z = (d^m-2^k)/d^m, numerator odd -> 1/(1-z) = d^m/(d^m-2^k): odd denominator
    one_minus_z_inv = frac_mod(Fraction(d ** m, d ** m - 2 ** k))
    rhs = (-frac_mod(g0) * one_minus_z_inv - frac_mod(g1 - g0) * Vz) % MOD
    # Mahler functional equation for V at z: V(z) = a0(z)/(1-z^k) + (a1(z)-a0(z)) V(z^k)
    a0 = sum(frac_mod(z ** r) for r, c in enumerate(s0) if c) % MOD
    a1 = sum(frac_mod(z ** r) for r, c in enumerate(s1) if c) % MOD
    zk = Fraction(2 ** k, d ** m) ** k
    Vzk = 0; zp = 1; zkm = frac_mod(zk)
    for t in range(NB // (k * k) + 2):
        if v[t]:
            Vzk = (Vzk + zp) % MOD
        zp = zp * zkm % MOD
    fe = (a0 * frac_mod(1 / (1 - zk)) + (a1 - a0) * Vzk - Vz) % MOD
    # real-place version (only meaningful if z<1, i.e. expanding: m log2 d > k)
    real = None
    if z < 1:
        mp.mp.dps = 60
        Nterm = 4000
        vv = fixed_point(s0, s1, a, Nterm * k)
        zr = mp.mpf(2) ** k / mp.mpf(d) ** m
        Vr = mp.fsum(zr ** t for t in range(Nterm) if vv[t])
        xr = -mp.mpf(g0.numerator) / g0.denominator / (1 - zr) - (mp.mpf((g1 - g0).numerator) / (g1 - g0).denominator) * Vr
        # direct real series  -sum 2^{k_i} d^{-(i+1)}
        Sr, i = mp.mpf(0), 0
        for kk, e in enumerate(vv):
            if e:
                Sr += mp.mpf(2) ** kk / mp.mpf(d) ** (i + 1); i += 1
        real = (mp.nstr(-Sr, 20), mp.nstr(xr, 20), mp.nstr(abs(-Sr - xr), 3), mp.nstr(zr ** Nterm, 3))
    return dict(k=k, m=m, z=str(z), parity_mismatch=bad, identity_ok=(rhs == x), mahler_fe_ok=(fe == 0), real=real)

def pd_delta_system(d):
    """Period doubling sigma: 0->01, 1->00 (m0=1, m1=0, delta=-1). Use tau=sigma^2: 0->0100, 1->0101
    (m0=1, m1=2, delta=+1).  Block identity with q-blocks of length 4:
       sum_t v_t 2^t d^{-N(t)} = sum_q (2^4 d^{-1})^q d^{-N(q)} h(v_q),  h(e)=sum_{r:tau(e)_r=1}2^r d^{-n_e(r)}
    i.e. the two series F_e(X) = sum_{q: v_q=e} X^q d^{-N(q)} evaluated at X = 2^4/d.  Check mod 2^NB that
       -(1/d) * [h(0)F_0(16/d) + h(1)F_1(16/d)] == Phi_d(PD)  and that F satisfies the linear Mahler
       system  F_e(X) = sum_{e'} H_{e,e'}(X) F_{e'}(X^4/d)  with H_{e,e'}(X)=sum_{r: tau(e')_r=e} X^r d^{-n_{e'}(r)}."""
    t0, t1 = [0, 1, 0, 0], [0, 1, 0, 1]
    v = fixed_point(t0, t1, 0, 4 * NB)
    x = phi_2adic(v, d)
    dinv = inv2(d)
    def F(e, X, nterms):
        s, N, Xp = 0, 0, 1
        for q in range(nterms):
            if v[q] == e:
                s = (s + Xp * pow(dinv, N, MOD)) % MOD
            N += v[q]
            Xp = Xp * X % MOD
        return s
    X1 = 16 * dinv % MOD
    def h(tw):
        s, n = 0, 0
        for r, c in enumerate(tw):
            if c:
                s = (s + pow(2, r, MOD) * pow(dinv, n, MOD)) % MOD; n += 1
        return s
    val = (-dinv * (h(t0) * F(0, X1, NB // 4 + 2) + h(t1) * F(1, X1, NB // 4 + 2))) % MOD
    # functional equation at X = X1: F_e(X1) = sum_e' H_{e,e'}(X1) F_e'(X1^4/d)
    X2 = pow(X1, 4, MOD) * dinv % MOD
    def H(e, tw, X):
        s, n, Xp = 0, 0, 1
        for r, c in enumerate(tw):
            if c == e:
                s = (s + Xp * pow(dinv, n, MOD)) % MOD
            n += c; Xp = Xp * X % MOD
        return s
    ok_fe = True
    for e in (0, 1):
        lhs = F(e, X1, NB // 4 + 2)
        rhs = (H(e, t0, X1) * F(0, X2, NB // 16 + 2) + H(e, t1, X1) * F(1, X2, NB // 16 + 2)) % MOD
        ok_fe &= (lhs == rhs)
    return dict(identity_ok=(val == x), system_fe_ok=ok_fe, parity_mismatch=check_parity(x, v, d))

if __name__ == "__main__":
    print("NB =", NB, "bits of 2-adic precision")
    print("(A,B,C) constant-weight morphisms (delta=0): x = -g0/(1-z) - (g1-g0) V(z), z=2^k/d^m")
    cases = [((0, 1), (1, 0), 0, "Thue-Morse"),
             ((0, 1, 1), (1, 0, 1), 0, "k=3,m=2: 011/101"),
             ((0, 1, 1), (1, 1, 0), 0, "k=3,m=2: 011/110"),
             ((0, 1, 1, 1), (1, 1, 0, 1), 0, "k=4,m=3: 0111/1101"),
             ((1, 0, 1, 1, 1), (1, 1, 1, 0, 1), 1, "k=5,m=4: 10111/11101")]
    for s0, s1, a, name in cases:
        for d in (3, 5, 7, 9, 11, 13, 101):
            r = mahler_constant_weight(s0, s1, a, d)
            print(f"  {name:22s} d={d:3d} z={r['z']:>12s} parity-check-mismatch={r['parity_mismatch']} "
                  f"identity={r['identity_ok']} MahlerFE={r['mahler_fe_ok']}" +
                  (f"  REAL: direct={r['real'][0]} mahler={r['real'][1]} |diff|={r['real'][2]} (tail~{r['real'][3]})" if r['real'] else ""))
    print("(D) period-doubling (delta=-1 -> sigma^2 has delta=+1): one-variable 2x2 Mahler system, X=16/d")
    for d in (3, 5, 7, 9):
        print("  d=%d" % d, pd_delta_system(d))
