"""Litmus tests a proof architecture must respect: which hypotheses can each half of the proof use?
(1) 3x+d, d odd, 3∤d: positive-integer cycles (primitive: gcd of cycle with d is 1) for small d -- shows the
    no-cycle half must use the constant d=1 arithmetically (cycles exist for d=5,7,...).  d=-1 <-> negative Collatz.
(2) 5x+1: orbits that apparently escape -- shows the no-divergence half must use 3<4 (drift log3-2log2<0)."""
import math
def T(x, a, d): return (a*x + d)//2 if x % 2 else x//2
def cycles(a, d, N, cap=10**12, steps=5000):
    found = {}
    for n0 in range(1, N+1):
        x, seen = n0, {}
        for s in range(steps):
            if x in seen or abs(x) > cap: break
            seen[x] = s; x = T(x, a, d)
        if x in seen:
            cyc = []; y = x
            while True:
                cyc.append(y); y = T(y, a, d)
                if y == x: break
            if math.gcd(min(cyc), d) == 1 or d in (1, -1):
                found[min(cyc)] = len(cyc)
    return found
for d in (1, -1, 5, 7, 11, 13):
    print(f"3x{d:+d}: cycles (min element: length in T-steps) from starts <= 2000:", cycles(3, d, 2000))
esc = []
for n0 in range(1, 60):
    x = n0
    for s in range(2000):
        x = T(x, 5, 1)
        if x.bit_length() > 300: esc.append(n0); break
print("5x+1: starts <= 59 whose orbit exceeds 2^300 within 2000 steps:", esc)
print("5x+1 cycles from starts <= 2000:", cycles(5, 1, 2000, cap=2**300, steps=3000))
