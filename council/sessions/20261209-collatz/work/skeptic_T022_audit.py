#!/usr/bin/env python3
"""SKEPTIC T022 audit of VISIONARY T021.
(A) V-011 Mahler identity, independent code path: x mod 2^NB from BACKWARD inversion of the parity word
    (x_t = 2x_{t+1} or (2x_{t+1}-1)/d), V(z) via the ITERATED functional equation V=A_n+B_n V(z^{k^n})
    (not the direct sum), random constant-weight k-uniform morphisms k<=7, d in {3,5,7,11,13,27}.
    Real place: same identity with mpmath when z<1.
(B) M0 side lemmas: g1-g0 != 0 (2-adic valuation = first mismatch position), B(z^{k^n}) != 0.
(C) CS bookkeeping, sharp form: log2 Pi_2 vs -log2(d)*|v[s+P,l)|_1 and log2 H vs log2(d)*N(s+P),
    exact p,q, on Thue-Morse (d=11) and Tribonacci{a,c} (d=3) windows.
(D) Thue-Morse: dio_N on prefix 2^13 (claimed 5/3) and kappa_11.
"""
import random, math
import mpmath as mp
random.seed(20261209)
NB = 400; MOD = 1 << NB

def fp(s0, s1, a, n):
    w = [a]
    while len(w) < n:
        w = [c for e in w for c in (s0 if e == 0 else s1)]
    return w[:n]

def x_backward(v, d, N):
    di = pow(d, -1, MOD); x = 0
    for t in range(N - 1, -1, -1):
        x = (2 * x) % MOD if v[t] == 0 else ((2 * x - 1) * di) % MOD
    return x

def mahler_side(s0, s1, a, d):
    k, m = len(s0), sum(s0)
    v = fp(s0, s1, a, 2 * NB)
    x = x_backward(v, d, NB)          # agrees with Phi_d(v) mod 2^NB
    di = pow(d, -1, MOD)
    z = (pow(2, k) * pow(di, m, MOD)) % MOD
    pz = lambda c, Z: sum(pow(Z, r, MOD) for r, e in enumerate(c) if e) % MOD
    # iterate V(Z) = a0(Z)/(1-Z^k) + (a1-a0)(Z) V(Z^k); after n steps Z^{k^n} has valuation k^{n+1} >= NB -> V ~ v_0
    coefA, coefB, Z = 0, 1, z
    while True:
        Zk = pow(Z, k, MOD)
        A = pz(s0, Z) * pow((1 - Zk) % MOD, -1, MOD) % MOD
        B = (pz(s1, Z) - pz(s0, Z)) % MOD
        vZ = (Z & -Z).bit_length() - 1
        r0_ = next(r for r in range(k) if s0[r] != s1[r])
        vB = (B & -B).bit_length() - 1 if B else NB
        assert vB == min(NB, r0_ * vZ), (vB, r0_, vZ)   # B(z^{k^j}) != 0: valuation r0*v(Z) exactly
        coefA = (coefA + coefB * A) % MOD; coefB = coefB * B % MOD; Z = Zk
        if Z == 0: break
    Vz = (coefA + coefB * v[0]) % MOD
    def g(c):
        s, n = 0, 0
        for r, e in enumerate(c):
            if e: s = (s + pow(2, r) * pow(di, n + 1, MOD)) % MOD; n += 1
        return s
    g0, g1 = g(s0), g(s1)
    rhs = (-g0 * pow((1 - z) % MOD, -1, MOD) - (g1 - g0) * Vz) % MOD
    diff = (g1 - g0) % MOD
    vg = (diff & -diff).bit_length() - 1
    r0 = next(r for r in range(k) if s0[r] != s1[r])
    ok_real = None
    if 2 ** k < d ** m:
        mp.mp.dps = 50
        w = fp(s0, s1, a, 3000)
        zr = mp.mpf(2) ** k / mp.mpf(d) ** m
        Sr, i = mp.mpf(0), 0
        for t, e in enumerate(w):
            if e: Sr -= mp.mpf(2) ** t / mp.mpf(d) ** (i + 1); i += 1
        def gr(c):
            s, n = mp.mpf(0), 0
            for r, e in enumerate(c):
                if e: s += mp.mpf(2) ** r / mp.mpf(d) ** (n + 1); n += 1
            return s
        Vr = mp.fsum(zr ** t for t in range(len(w) // k) if w[t])
        ok_real = abs(Sr - (-gr(s0) / (1 - zr) - (gr(s1) - gr(s0)) * Vr)) < mp.mpf(10) ** -40
    return rhs == x, vg == r0, ok_real

def aperiodic(v):
    h = v[len(v) // 2:]
    return not any(h[p:] == h[:-p] for p in range(1, len(h) // 4))

print("(A,B) V-011 identity, independent path, NB=%d" % NB)
tot = okA = okB = okR = nR = 0
cases = 0
while cases < 60:
    k = random.randint(2, 7); m = random.randint(1, k - 1)
    def rw():
        pos = random.sample(range(k), m); return [1 if r in pos else 0 for r in range(k)]
    s0, s1 = rw(), rw()
    if s0 == s1: continue
    a = random.choice([0, 1]); s = s0 if a == 0 else s1
    if s[0] != a: continue
    if not aperiodic(fp(s0, s1, a, 4000)): continue
    cases += 1
    for d in (3, 5, 7, 11, 13, 27):
        A, Bv, R = mahler_side(s0, s1, a, d)
        tot += 1; okA += A; okB += Bv
        if R is not None: nR += 1; okR += R
print(f"  morphisms={cases}, (morphism,d) pairs={tot}: identity mod 2^{NB} ok={okA}; v2(g1-g0)=first mismatch ok={okB}; real place ok={okR}/{nR}")

# (C) sharp bookkeeping for CS
def windows(v, N, d):
    import numpy as np
    a = np.asarray(v[:N], dtype=np.int8); best = {}
    for P in range(2, N // 2):
        eq = a[P:] == a[:-P]; M = len(eq)
        nf = np.where(~eq, np.arange(M), M); nf = np.minimum.accumulate(nf[::-1])[::-1]
        run = nf - np.arange(M); s = np.arange(M)
        ok = (run >= 1) & (s + P + run < N)
        sp = (s + P)[ok]; r = (sp + run[ok]) / sp; sc = np.floor(np.log2(sp)).astype(int)
        for j in np.unique(sc):
            msk = sc == j; i = int(np.argmax(np.where(msk, r, -1)))
            if j not in best or r[i] > best[j][0]: best[j] = (float(r[i]), int(s[ok][i]), P, int(run[ok][i]))
    return [best[j] for j in sorted(best) if j >= 5]

def cs_check(name, v, d, N):
    mp.mp.prec = 3 * N + 200
    xi, i = mp.mpf(0), 0
    for t, e in enumerate(v):
        if e: xi -= mp.mpf(2) ** t / mp.mpf(d) ** (i + 1); i += 1
    MODN = 1 << (N + 64)
    x = x_backward(v, d, N + 64) % MODN if N + 64 <= NB else None
    print(f"  {name}, d={d}:  (s,P,n) | log2 Pi2 | -log2(d)|v[s+P,l)|_1 | log2 H | log2(d) N(s+P)")
    L2 = math.log2(d)
    for r, s, P, n in windows(v, N, d):
        U, V = v[:s], v[s:s + P]; mU, m = sum(U), sum(V)
        q = d ** mU * (2 ** P - d ** m)
        # p from y = Phi(U V^inf) = -( c(U)/d^mU + 2^s c(V)/(d^mU (d^m - 2^P)) ) with c(w)=sum 2^{k_i} d^{|w|_1-1-i}
        def c(w):
            cc, j = 0, 0
            for t, e in enumerate(w):
                if e: cc = d * cc + 2 ** t
            return cc
        # y*q = -(cU*(2^P-d^m) - 2^s cV)  ->  p
        p = -(c(U) * (2 ** P - d ** m) - 2 ** s * c(V))
        ell = s + P + n
        A2 = ((p - 0) * 1)  # placeholder
        # 2-adic: |q(x-y)|_2 = |xq - p|_2 ; compute with exact window agreement: v2 >= ell guaranteed; measure exactly
        val = None
        # direct exact 2-adic valuation of (x q - p) using x mod 2^(N+64) built from v (N+64 <= len(v) required)
        xm = x_backward(v, d, min(len(v), NB))
        t_ = (xm * q - p) % MOD
        val = (t_ & -t_).bit_length() - 1 if t_ else NB
        y = mp.mpf(p) / q
        lp = math.log2(abs(q)) + float(mp.log(abs(xi - y), 2)) - val
        if d == 3:
            pp, e3 = abs(p), 0
            while pp % 3 == 0 and pp: pp //= 3; e3 += 1
            lp -= e3 * math.log2(3)
        H = max(abs(q) and math.log2(d ** mU * 2 ** P), (mU + m) * L2, math.log2(abs(p)))
        print(f"    {str((s,P,n)):18s} {lp:9.1f} {-L2*sum(v[s+P:ell]):9.1f} | {H:8.1f} {L2*(mU+m):8.1f}   (v2(xq-p)={val} >= l={ell})")

tm = fp([0, 1], [1, 0], 0, NB)
cs_check("Thue-Morse", tm, 11, 360)
trib = {0: [0, 1], 1: [0, 2], 2: [0]}; w = [0]
while len(w) < NB: w = [c for e in w for c in trib[e]]
cs_check("Tribonacci ones={a,c}", [1 if c in (0, 2) else 0 for c in w[:NB]], 3, 360)

# (D) Thue-Morse dio on prefix 2^13
import numpy as np
v = np.asarray(fp([0, 1], [1, 0], 0, 1 << 13), dtype=np.int8); N = len(v); best = (1, None)
for P in range(1, N // 2):
    eq = v[P:] == v[:-P]; M = len(eq)
    nf = np.where(~eq, np.arange(M), M); nf = np.minimum.accumulate(nf[::-1])[::-1]
    run = nf - np.arange(M); s = np.arange(M); sp = s + P
    ok = (sp >= 24) & (sp <= N // 3) & (s + P + run < N)
    if ok.any():
        r = (sp + run)[ok] / sp[ok]; j = int(np.argmax(r))
        if r[j] > best[0]: best = (float(r[j]), (int(s[ok][j]), P, int(run[ok][j])))
print(f"(D) Thue-Morse dio_N (N=2^13, s+P>=24) = {best[0]:.6f} at {best[1]}; 5/3={5/3:.6f}; kappa_11=(1/2)log2 11={0.5*math.log2(11):.4f}")
