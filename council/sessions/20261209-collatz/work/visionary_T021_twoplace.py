#!/usr/bin/env python3
"""VISIONARY T021: the Subspace inequality for Collatz approximants, one place versus two places.

Word v (expanding: density of ones > 1/log2 d), x = Phi_d(v) = -sum 2^{k_i} d^{-(i+1)}  in Q_2,
xi = -sum 2^{k_i} d^{-(i+1)} in R (same series, converges in R because v is expanding).
Window (s,P,n): v[s,s+P+n) has period P, U=v[0,s), V=v[s,s+P), l = s+P+n, m=|V|_1, mU=|U|_1.
Approximant y = Phi_d(U V^inf) = p/q,  q = d^{mU}(2^P - d^m) = X1 - X2,  X1 = d^{mU} 2^P, X2 = d^{mU+m}, X3 = p.
(If V is expanding, y is also -S_R(U V^inf): its real orbit ends on the cycle r_V, so its growth constant is 0.)

Point X=(X1,X2,X3), forms:   inf: X1, X2, L_inf = xi(X1-X2)-X3   |   2: X1, X2, L_2 = x(X1-X2)-X3   |   3: X1, X2, X3.
  two-place product   Pi_2 = |L_inf|_inf |L_2|_2 |X3|_3            (S-unit coordinates cancel: |X|_inf|X|_2|X|_3=1)
  one-place product   Pi_1 = |X3|_inf |L_2|_2 |X3|_3                (forms X1,X2,X3 at inf)  -- for RATIONAL x this
                      is exactly the product formula of the integer b*q*(x-y), i.e. Lemma R.
Ledger prediction:  log2 Pi_1 ~ kappa(s+P) - l ,   log2 Pi_2 ~ kappa(s+P) - kappa*l.
Subspace needs log2 Pi < -eps*log2 H.  We print e = log2 Pi / log2 H for the best window at each scale.
"""
import json, math, sys
import mpmath as mp
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from visionary_T021_survey import fixed_point

def cW(w, d):
    c, m = 0, 0
    for i, e in enumerate(w):          # appending letter: c -> d c + 2^i if e==1
        if e:
            c = d * c + (1 << i); m += 1
    return c, m

def v2(n):
    return (n & -n).bit_length() - 1 if n else 10 ** 9

def v3(n):
    k = 0
    while n % 3 == 0 and n:
        n //= 3; k += 1
    return k

def windows_by_scale(v, d, N):
    """best ratio window with expanding V for each dyadic scale of s+P."""
    import numpy as np
    a = np.asarray(v[:N], dtype=np.int8)
    c1 = np.concatenate([[0], np.cumsum(a)])
    best = {}
    L2d = math.log2(d)
    for P in range(1, N // 2):
        eq = a[P:] == a[:-P]
        M = len(eq)
        nf = np.where(~eq, np.arange(M), M)
        nf = np.minimum.accumulate(nf[::-1])[::-1]
        run = nf - np.arange(M)
        s = np.arange(M)
        mV = c1[s + P] - c1[s]
        ok = (run >= 1) & (mV * L2d > P) & (s + P + run < N)
        if not ok.any(): continue
        sp = (s + P)[ok]; r = (sp + run[ok]) / sp
        sc = np.floor(np.log2(sp)).astype(int)
        for j in np.unique(sc):
            mask = sc == j
            i = int(np.argmax(np.where(mask, r, -1)))
            if j not in best or r[i] > best[j][0]:
                best[j] = (float(r[i]), int(s[ok][i]), P, int(run[ok][i]))
    return [best[j] for j in sorted(best) if j >= 3]

def analyse(name, v, d, N):
    NB = N + 64
    MOD = 1 << NB
    dinv = pow(d, -1, MOD)
    xs, i = 0, 0
    for k in range(NB):
        if v[k]:
            xs = (xs + pow(2, k, MOD) * pow(dinv, i + 1, MOD)) % MOD; i += 1
    x = (-xs) % MOD
    alpha = sum(v[:N]) / N
    kap = alpha * math.log2(d)
    mp.mp.prec = int(3 * N) + 200
    xi, i = mp.mpf(0), 0
    for k in range(len(v)):
        if v[k]:
            xi -= mp.mpf(2) ** k / mp.mpf(d) ** (i + 1); i += 1
    print(f"\n== {name}, d={d}, alpha={alpha:.4f}, kappa={kap:.4f}  (N={N}; xi = {mp.nstr(xi, 15)})")
    print("   (s,P,n)            ratio   A2=v2(x-y)  l   | Ainf=-log2|xi-y|  (kappa-1)l | log2H  | e1=log2Pi1/log2H  pred | e2=log2Pi2/log2H  pred")
    for ratio, s, P, n in windows_by_scale(v, d, N):
        U, V = v[:s], v[s:s + P]
        cU, mU = cW(U, d); cV, m = cW(V, d)
        DV = (1 << P) - d ** m
        q = d ** mU * DV
        p = (1 << s) * cV - cU * DV
        l = s + P + n
        A2 = min(v2((p - x * q) % MOD), NB)
        y = mp.mpf(p) / q
        Ainf = -float(mp.log(abs(xi - y), 2))
        Hp = math.log2(abs(p)); Hq = math.log2(abs(q))
        H = max(math.log2(d) * mU + P, math.log2(d) * (mU + m), Hp)
        e3 = v3(p) * math.log2(3) if d == 3 else 0.0
        lp1 = Hp - e3 - A2
        lp2 = Hq - A2 - Ainf - e3
        print(f"   {str((s, P, n)):18s} {ratio:6.3f}  {A2:6d} {l:6d}  | {Ainf:10.1f} {((kap - 1) * l):10.1f} | {H:7.1f} | {lp1 / H:+8.3f} {(kap * (s + P) - l) / H:+7.3f} | {lp2 / H:+8.3f} {(kap * (s + P) - kap * l) / H:+7.3f}")

if __name__ == "__main__":
    N = 2500
    sv = json.load(open(__file__.rsplit('/', 1)[0] + '/visionary_T021_survivor.json'))
    sig = {int(e): w for e, w in sv['sigma'].items()}
    u = fixed_point(sig, 0, 3 * N)
    v = [sv['tau'][e] for e in u]
    analyse("random 16-letter 5-automatic SURVIVOR of Lemma R", v, 3, N)
    trib = {0: [0, 1], 1: [0, 2], 2: [0]}
    w = [0]
    while len(w) < 3 * N: w = [c for e in w for c in trib[e]]
    analyse("Tribonacci, ones = {a,c}  (Lemma R already fires)", [1 if c in (0, 2) else 0 for c in w[:3 * N]], 3, N)
    tm = fixed_point({0: [0, 1], 1: [1, 0]}, 0, 3 * N)
    analyse("Thue-Morse for 11x+1 (Lemma R fails: dio 5/3 < kappa 1.73; Mahler applies)", tm, 11, N)
