#!/usr/bin/env python3
r"""SCHOLAR T027: effective Theorem H (hyperbola pairs) via Bombieri-Weil with explicit constant.

Setting (SKEPTIC T018): p odd prime, k1 != k2 in F_p^*, H_k = {(x, <k/x>) : 1<=x<=p-1}.
E*: pairs (x1,x2) in (F_p^*)^2 with x1 + k1/x1 = x2 + k2/x2 (mod p).
Q = #{(x1,x2) in E*: 1 <= x1 + y1 - x2 <= p-1 (integers)}, y1=<k1/x1>.

Claims checked here:
 (1) the smooth model C (w^2 = (x^2+k1)^2 - 4 k2 x^2) has genus 1; E* = C(F_p) minus 4 rational points
     over x1 in {0, inf}; so |E*| >= p - 3 - 2 sqrt p (Hasse).
 (2) |S*_h| <= 8 sqrt p for all h in F_p^3 \ 0, S*_h = sum_{E*} e_p(h1 x1 + h2 y1 + h3 x2)
     (Bombieri-Weil / Artin-Schreier: L-degree 2g-2+sum(n_P+1) = 2r, r<=4 simple poles).
 (3) minorant: Q >= (|A|/p^3)|E*| - (1-|A|/p^3) 8 sqrt p, A = {|t_i|<=m, |t1+t2-t3|<=m}, m=floor((p-3)/4).
 (4) explicit p0 with: lower bound > 2  (=> some line has >=3 points), and the linear count.
"""
import numpy as np, math, random, sys

def Estar(p, k1, k2):
    inv = [0] + [pow(x, p - 2, p) for x in range(1, p)]
    s2 = {}
    for x2 in range(1, p):
        s2.setdefault((x2 + k2 * inv[x2]) % p, []).append(x2)
    pts = []
    for x1 in range(1, p):
        y1 = k1 * inv[x1] % p
        for x2 in s2.get((x1 + y1) % p, []):
            pts.append((x1, y1, x2))
    return pts

def Q_exact(p, pts):
    return sum(1 for (x1, y1, x2) in pts if 1 <= x1 + y1 - x2 <= p - 1)

def max_sum(p, pts):
    P = np.array(pts, dtype=np.int64)
    best = 0.0
    hs = np.arange(p)
    # S_h for all h: loop over h1,h2, vectorize h3
    for h1 in range(p):
        for h2 in range(p):
            ph = (h1 * P[:, 0] + h2 * P[:, 1]) % p           # (N,)
            arg = (ph[None, :] + hs[:, None] * P[None, :, 2]) % p  # (p, N)
            S = np.exp(2j * np.pi * arg / p).sum(axis=1)
            if h1 == 0 and h2 == 0:
                S[0] = 0
            best = max(best, np.abs(S).max())
    return best

def A_size(p):
    m = (p - 3) // 4
    s = np.arange(-2 * m, 2 * m + 1)
    mult = 2 * m + 1 - np.abs(s)                 # #(t1,t2) in [-m,m]^2 with t1+t2=s
    lo = np.maximum(s - m, -m); hi = np.minimum(s + m, m)
    return int((mult * np.clip(hi - lo + 1, 0, None)).sum())

def lower_bound(p):
    a = A_size(p) / p**3
    E = p - 3 - 2 * math.sqrt(p)
    return a * E - (1 - a) * 8 * math.sqrt(p), a

if __name__ == '__main__':
    random.seed(1)
    print("== (1),(2): sizes of E* and max |S*_h| / sqrt p (all h != 0) ==")
    for p in [31, 53, 79, 101]:
        for _ in range(2):
            k1, k2 = random.sample(range(1, p), 2)
            pts = Estar(p, k1, k2)
            M = max_sum(p, pts)
            print(f"p={p} k=({k1},{k2}) |E*|={len(pts)} (Hasse floor {p-3-2*math.sqrt(p):.1f})"
                  f" max|S_h|={M:.2f} = {M/math.sqrt(p):.3f} sqrt p (bound 8)")
    print("== (3): exact Q vs explicit lower bound ==")
    for p in [101, 1009, 10007, 20011]:
        k1, k2 = random.sample(range(1, p), 2)
        pts = Estar(p, k1, k2)
        lb, a = lower_bound(p)
        print(f"p={p} |A|/p^3={a:.5f} Q={Q_exact(p, pts)} (2/3)|E*|={2*len(pts)/3:.0f} lower bound={lb:.1f}")
    print("== (4): explicit p0 ==")
    # find smallest p beyond which lower bound > 2 (monotone check on primes up to 1e5)
    def isprime(n):
        if n < 2: return False
        for d in range(2, int(n**0.5) + 1):
            if n % d == 0: return False
        return True
    # lower_bound is increasing in p on this range; scan primes from 9000 upward in steps, then refine
    p = 3
    while not (isprime(p) and lower_bound(p)[0] > 2): p += 2
    print("first prime with explicit bound Q > 2:", p, "bound", round(lower_bound(p)[0], 2))
    bad = [q for q in range(p, p + 20000, 2) if isprime(q) and lower_bound(q)[0] <= 2]
    print("primes in [p, p+4000] where it fails again:", bad)
    for p in [9000, 9500, 10000, 12000, 20000, 50000, 10**6]:
        lb, a = lower_bound(p)
        print(f"p~{p}: bound on Q = {lb:.1f};  bad antidiagonals >= (Q-2)/4 = {(lb-2)/4:.1f};"
              f" ratio to p/48 = {((lb-2)/4)/(p/48):.3f}")
