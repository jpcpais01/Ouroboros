# SKEPTIC opening idea checks.
# (1) Exact first moment of collinear triples, independent-row model (each row: 2 distinct uniform columns),
#     compared with the predicted asymptotic (24/pi^2) n ln n.  Threshold for 2n points: E vs log #configs ~ 2 n ln n.
# (2) Two-translate linear construction mod p: 2p points, 2 per row/col, <=2 points on every line whose
#     direction (u,v) has v - u k != 0 mod p. Check by brute force, and report the smallest-height direction that fails.
import math, sys
from math import gcd

def first_moment(n):
    # E = 8 * sum_{i<j<k} N(d1,d2)/n^3,  N = #{(a,c) in [0,n)^2 : a = c mod m}, m = (d1+d2)/gcd(d1,d2)
    def N(m):
        q, r = divmod(n, m)
        return r*(q+1)**2 + (m-r)*q**2
    E = 0.0
    for D in range(2, n):
        rows = n - D           # number of (i,k) with k-i=D
        s = 0
        for d1 in range(1, D):
            s += N(D // gcd(d1, D - d1))
        E += rows * s
    return 8*E / n**3

for n in [50, 100, 200, 400, 800]:
    E = first_moment(n)
    print(f"n={n:4d}  E={E:10.1f}  E/(n ln n)={E/(n*math.log(n)):.4f}   (24/pi^2={24/math.pi**2:.4f})")

def collinear_triples(S):
    from collections import defaultdict
    lines = defaultdict(set)
    S = list(S)
    for a in range(len(S)):
        for b in range(a+1, len(S)):
            (x1,y1),(x2,y2) = S[a],S[b]
            u, v = x2-x1, y2-y1
            g = gcd(u, v); u//=g; v//=g
            if u < 0 or (u == 0 and v < 0): u, v = -u, -v
            c = v*x1 - u*y1
            lines[(u,v,c)].update([S[a],S[b]])
    return {k: s for k, s in lines.items() if len(s) >= 3}

def construction(p, k):
    return [(x, (k*x + c) % p) for c in (0,1) for x in range(p)]

for p in [53, 101, 211]:
    best = None
    for k in range(1, p):
        bad = collinear_triples(construction(p, k))
        h = min(max(abs(u),abs(v)) for (u,v,c) in bad) if bad else 10**9
        if best is None or h > best[0]: best = (h, k, len(bad))
    print(f"p={p}: best k={best[1]}: every rich line has direction height >= {best[0]}  (sqrt p = {math.sqrt(p):.1f}); #rich lines {best[2]}")
