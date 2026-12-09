"""SKEPTIC opening idea round.
(1) Terras: n mod 2^k -> parity vector of first k steps of accelerated map T is a bijection (local info is blind).
(2) Maps with the SAME heuristic drift as 3x+1 but different global behaviour: 3x+d (d odd, 3∤d) and 5x+1.
"""
import math, sys
def T(n, a=3, d=1):
    return n//2 if n % 2 == 0 else (a*n+d)//2 if (a*n+d)%2==0 else a*n+d

# (1) bijection check
for k in range(1, 19):
    seen = set()
    for n in range(2**k):
        v, m = 0, n
        for i in range(k):
            v = 2*v + (m & 1); m = (3*m+1)//2 if m & 1 else m//2
        seen.add(v)
    assert len(seen) == 2**k, k
print("(1) parity-vector map mod 2^k is a bijection for k=1..18: OK")

# (2) cycles of x -> (a x + d)/2 or x/2 on positive integers, start <= B
def cycles(a, d, B=200000, cap=10**12):
    found = {}; diverge = 0
    for n0 in range(1, B+1):
        if math.gcd(n0, d) != 1: continue
        seen = {}; m = n0; i = 0
        while m not in seen and m < cap:
            seen[m] = i; m = m//2 if m % 2 == 0 else (a*m+d)//2; i += 1
        if m >= cap: diverge += 1; continue
        # extract cycle
        cyc = [m]; x = m//2 if m%2==0 else (a*m+d)//2
        while x != m: cyc.append(x); x = x//2 if x%2==0 else (a*x+d)//2
        found.setdefault(min(cyc), (len(cyc), sum(c%2 for c in cyc)))
    return found, diverge
for (a, d, B) in [(3,1,200000),(3,-1,200000),(3,5,50000),(3,7,50000),(3,11,50000),(3,13,50000),(3,17,50000),(3,19,50000),(3,23,20000),(3,25,20000),(5,1,2000)]:
    if d < 0:
        # 3x-1 on positives == 3x+1 on negatives
        f, dv = cycles(3, -1, B)
    else:
        f, dv = cycles(a, d, B)
    print(f"({a}x{d:+d}) starts<= {B}: cycles (min elt: (length, #odd)) = {dict(sorted(f.items()))}; 'escaped' past 1e12: {dv}")
print("heuristic drift per accelerated step: 3x+d ->", 0.5*math.log(3/4), "; 5x+1 ->", 0.5*math.log(5/4))
