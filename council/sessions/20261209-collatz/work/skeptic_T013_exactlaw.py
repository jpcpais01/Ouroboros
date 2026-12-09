"""SKEPTIC T013: exact-rational law of X_n mod 3^n (n<=5) and |mu_n(2^s)| to 40 digits, to compare with the
stored L(n) of craftsman_T010_certified_R.json (rounding-direction check of the float conversion)."""
from fractions import Fraction as Fr
import mpmath as mp, json
mp.mp.dps = 40
def law(n):
    if n == 0: return {0: Fr(1)}
    prev = law(n-1); N = 3**n; Pd = 2*3**(n-1); inv2 = pow(2, -1, N); out = {}
    c = inv2; norm = Fr(1, 1) / (1 - Fr(1, 2**Pd))
    for r in range(1, Pd+1):
        w = Fr(1, 2**r) * norm
        for y, py in prev.items():
            x = c * (1 + 3*y) % N; out[x] = out.get(x, 0) + w*py
        c = c*inv2 % N
    return out
d = json.load(open('craftsman_T010_certified_R.json'))
for n in range(1, 6):
    L = law(n); s = d[str(n)]['s']; N = 3**n
    assert sum(L.values()) == 1
    z = mp.fsum(mp.mpf(p.numerator)/p.denominator * mp.expjpi(mp.mpf(2*((2**s)*x % N))/N) for x, p in L.items())
    print(n, s, mp.nstr(abs(z), 25), repr(d[str(n)]['L']), 'stored L <= true value:', mp.mpf(d[str(n)]['L']) <= abs(z))
