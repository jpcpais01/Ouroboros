#!/usr/bin/env python3
"""INTUITIONIST opening idea: the number is a pipe (binary future in, ternary past out).

Accelerated map T(n)=n/2 (n even), (3n+1)/2 (n odd). Parity word w=e_0..e_{k-1}, m=#ones,
c_w = sum_i 3^{m-1-i} 2^{k_i} (k_i = positions of the ones), so T^k n = (3^m n + c_w)/2^k.

Checks (exact integer arithmetic):
 [A] AP-to-AP: T^k maps {n = a_w mod 2^k} increasingly and bijectively onto {n' = c_w 2^-k mod 3^m}
     (checked for every word of length k<=12 on a window of n).
 [B] Ternary ceiling: n < 2^k  ==>  T^k n < 3^m + (3/2)^m ; and n <= 2^k - 2^(k-m) ==> T^k n < 3^m,
     so T^k n = R_k := least nonneg residue of c_w 2^-k mod 3^m  (the past, read in base 3).
 [C] Self-generation: for k >= L(n)+1 (L = bitlength), e_k = R_k mod 2 = (#digits '1' of R_k in base 3) mod 2.
 [D] Positivity lives in the 'disagreement stream' delta_k = e_k xor (R_k mod 2):
     n>0 -> delta eventually 0; n<0 -> delta eventually 1; random 2-adic x -> fair coin.
 [E] Self-generated regime statistics on random big n: density of ones, and conditional on heavy past.
"""
import random, math, itertools, sys

def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def word(n, k):
    w = []
    for _ in range(k):
        w.append(n & 1); n = T(n)
    return w

def cw(w):
    c = 0
    for k, e in enumerate(w):
        if e: c = 3 * c + 2 ** k
    return c

def ones1_base3(n):
    s = 0
    while n:
        n, d = divmod(n, 3); s += (d == 1)
    return s

random.seed(20261209)
out = []
P = out.append

# [A] AP-to-AP
bad = 0; tested = 0
for k in range(1, 13):
    inv = {tuple(word(n, k)): n for n in range(2 ** k)}
    assert len(inv) == 2 ** k
    for w in itertools.product((0, 1), repeat=k):
        m = sum(w); c = cw(w)
        a = inv[w]   # a_w: unique residue mod 2^k with this parity word (Terras)
        b = (c * pow(2, -k, 3 ** m)) % (3 ** m) if m else 0
        prev = None
        for j in range(6):
            n = a + j * 2 ** k
            x = n
            for _ in range(k): x = T(x)
            tested += 1
            if (3 ** m * n + c) % 2 ** k or x != (3 ** m * n + c) // 2 ** k or (m and x % 3 ** m != b): bad += 1
            if prev is not None and x - prev != 3 ** m: bad += 1
            prev = x
P(f"[A] AP-to-AP: {tested} (word,n) cases, k<=12, failures {bad}")

# [B] ternary ceiling + [C] self-generation on orbits
bad_ceil = bad_res = bad_par = bad_tri = 0; cases = 0; worst = 0.0
for trial in range(3000):
    L = random.randint(2, 120)
    n0 = random.randrange(2 ** (L - 1), 2 ** L)
    n = n0; w = []
    k = 0
    while n > 2 or k <= L + 1:
        if k >= L:
            m = sum(w); c = cw(w)
            cases += 1
            if m:
                worst = max(worst, n / 3 ** m)
                if not n < 3 ** m + 1.5 ** m: bad_ceil += 1
            if k >= L + 1 and m:
                R = (c * pow(2, -k, 3 ** m)) % 3 ** m
                if R != n: bad_res += 1
                if (R & 1) != (n & 1): bad_par += 1
                if ones1_base3(R) % 2 != (n & 1): bad_tri += 1
        w.append(n & 1); n = T(n); k += 1
        if k > 20 * L + 200: break
P(f"[B] ternary ceiling n_k < 3^m+(3/2)^m for k>=L: {cases} cases, failures {bad_ceil}; max n_k/3^m_k = {worst:.4f}")
P(f"[C] n_k == R_k (least residue of c_w 2^-k mod 3^m) for k>=L+1: failures {bad_res}; parity e_k == R_k mod 2: failures {bad_par}; e_k == #1-trits(R_k) mod 2: failures {bad_tri}")

# [D] disagreement stream
def delta_stream(x, K, prec):
    # x a 2-adic integer given modulo 2^prec (prec >> K); returns delta_k for k<K
    mod = 2 ** prec
    xs = x % mod; w = []; d = []
    for k in range(K):
        e = xs & 1
        m = sum(w)
        if m:
            R = (cw(w) * pow(2, -k, 3 ** m)) % 3 ** m
            d.append(e ^ (R & 1))
        else:
            d.append(None)
        w.append(e)
        xs = (xs // 2) if e == 0 else ((3 * xs + 1) // 2)   # precision drops by one bit per step
    return d

for x, name in [(27, "+27"), (-27, "-27"), (-1, "-1"), (-17, "-17"), (7, "+7")]:
    d = delta_stream(x, 140, 400)
    tail = [t for t in d[60:140]]
    P(f"[D] x={name:>4}: delta on k in [60,140): mean {sum(tail)/len(tail):.3f}")
fr = []
for t in range(40):
    x = random.getrandbits(600)
    d = delta_stream(x, 200, 600)
    fr.append(sum(d[50:200]) / 150)
P(f"[D] random 2-adic x (40 samples): mean delta on [50,200) = {sum(fr)/len(fr):.3f}  (min {min(fr):.2f}, max {max(fr):.2f})")
# rationals with odd denominator: x=a/b in Z_2
for a, b in [(1, 5), (-1, 5), (7, 13), (-7, 13), (1, 3), (-1, 3)]:
    prec = 400; x = (a * pow(b, -1, 2 ** prec)) % 2 ** prec
    d = delta_stream(x, 200, prec)
    P(f"[D] x={a}/{b}: mean delta on [100,200) = {sum(d[100:200])/100:.2f}")

# [E] self-generated regime statistics
ones = tot = 0
heavy_next = heavy_cnt = 0; light_next = light_cnt = 0
mod3 = {1: [0, 0], 2: [0, 0]}
B = 30; F = 30; theta = math.log(2, 3)
for trial in range(300):
    L = 2000
    n = random.getrandbits(L) | (1 << (L - 1))
    seq = []; res3 = []
    while n > 2:
        seq.append(n & 1); res3.append(n % 3); n = T(n)
    seq = seq[L + 1:]; res3 = res3[L + 1:]
    ones += sum(seq); tot += len(seq)
    for i in range(B, len(seq) - F, 7):
        past = sum(seq[i - B:i]) / B; fut = sum(seq[i:i + F]) / F
        if past >= theta: heavy_next += fut; heavy_cnt += 1
        else: light_next += fut; light_cnt += 1
    for e, r in zip(seq, res3):
        if r: mod3[r][e] += 1
P(f"[E] self-generated regime (k>L, 300 random 2000-bit n): {tot} steps, density of ones {ones/tot:.4f}; mean self-generated length / L = {tot/300/2000:.3f}")
P(f"[E] next-{F} density after heavy past (last {B} >= theta): {heavy_next/heavy_cnt:.4f} (n={heavy_cnt}); after light past: {light_next/light_cnt:.4f} (n={light_cnt})")
P(f"[E] P(odd | n=1 mod 3) = {mod3[1][1]/sum(mod3[1]):.4f}, P(odd | n=2 mod 3) = {mod3[2][1]/sum(mod3[2]):.4f}, P(n=2 mod 3) = {sum(mod3[2])/(sum(mod3[1])+sum(mod3[2])):.4f}")
print("\n".join(out))
