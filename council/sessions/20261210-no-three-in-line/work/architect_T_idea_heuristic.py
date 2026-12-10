# ARCHITECT idea round: (1) constants of the Guy-Kelly / Ellmann heuristic,
# (2) number T(n) of collinear triples in the n x n grid vs (3/pi^2) n^4 ln n,
# (3) expected number of collinear triples of a random 2n-set with 2 per row/col
#     (non-axis triples, independent density 2/n model) vs entropy ~ 2 n ln n.
from math import gcd, pi, log, sqrt
print("cbrt(2pi^2/3) =", (2*pi**2/3)**(1/3), "  pi/sqrt3 =", pi/sqrt(3))
def T(n, axis=True):
    # unordered collinear triples = sum over ordered-by-extremes pairs (P,R) of (#lattice pts strictly between)
    s = 0
    for dx in range(0, n):
        for dy in range(-(n-1), n):
            if dx == 0 and dy <= 0: continue
            if not axis and (dx == 0 or dy == 0): continue
            g = gcd(dx, abs(dy))
            s += (n-dx)*(n-abs(dy))*(g-1)
    return s
for n in [50, 100, 200, 400, 800]:
    t = T(n); t2 = T(n, axis=False)
    print(n, "T/(n^4 ln n) =", round(t/(n**4*log(n)),4), " nonaxis: ", round(t2/(n**4*log(n)),4),
          "  E[nonaxis triples]/(n ln n) ~", round(t2*(2/n)**3/(n*log(n)),3))
print("3/pi^2 =", 3/pi**2, "  8*3/pi^2 =", 24/pi**2)
