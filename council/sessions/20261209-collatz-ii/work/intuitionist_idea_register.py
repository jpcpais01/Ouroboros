#!/usr/bin/env python3
"""The self-generating register F(w) = parity of the least residue of c_w 2^-k mod 3^m (w of length k, m ones).
 [1] sign test: positive n follow e_k = F(w_k) for k >= L+1; negative n follow e_k = 1 xor F(w_k) for k >= L(|n|)+1.
 [2] restoring force?  P(F=1 | m/k) over ALL words of length k (Haar), and over 'integer-like' words (R < 3^m 2^-j)."""
import itertools, collections, random
def T(n): return n//2 if n%2==0 else (3*n+1)//2
def F_of(c, k, m):
    return ((c * pow(2, -k, 3**m)) % 3**m) & 1 if m else 0
random.seed(7)
bad = {+1: 0, -1: 0}; cnt = {+1: 0, -1: 0}
for t in range(4000):
    L = random.randint(2, 60); a = random.randrange(2**(L-1), 2**L)
    for sgn in (+1, -1):
        n = sgn * a; c = 0; m = 0
        for k in range(12 * L + 40):
            e = n & 1
            if k >= L + 1 and m:
                f = F_of(c, k, m); cnt[sgn] += 1
                if (sgn > 0 and e != f) or (sgn < 0 and e != 1 - f): bad[sgn] += 1
            if e: c = 3*c + 2**k; m += 1
            n = T(n)
print(f"[1] positive n: e_k == F(w_k) for k>=L+1: {cnt[1]} checks, {bad[1]} failures")
print(f"[1] negative n: e_k == 1-F(w_k) for k>=L+1: {cnt[-1]} checks, {bad[-1]} failures")
for K in (16, 20):
    tab = collections.defaultdict(lambda: [0, 0]); tabI = collections.defaultdict(lambda: [0, 0])
    for w in itertools.product((0, 1), repeat=K):
        c = 0; m = 0
        for k, e in enumerate(w):
            if e: c = 3*c + 2**k; m += 1
        if m == 0: continue
        R = (c * pow(2, -K, 3**m)) % 3**m
        b = round(4 * m / K) / 4
        tab[b][R & 1] += 1
        if R * 2**8 < 3**m: tabI[b][R & 1] += 1
    print(f"[2] K={K}: P(F=1 | ones-fraction ~ b), all words:", {b: round(v[1]/sum(v), 4) for b, v in sorted(tab.items())})
    print(f"    integer-like words (R < 3^m/2^8):", {b: (round(v[1]/sum(v), 3), sum(v)) for b, v in sorted(tabI.items())})
