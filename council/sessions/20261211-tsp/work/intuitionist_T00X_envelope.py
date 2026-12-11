"""p*(G) for the 'envelope' family (two triangles with x=1/2 joined by three paths of x=1 edges, k interior
vertices per path): the classical 4/3-tight half-integral family.  Uses intuitionist_T00X_cycle_removal.pstar."""
import sys
from fractions import Fraction
from intuitionist_T00X_cycle_removal import pstar
def envelope(ks):
    E = []; nxt = 6
    a = [0, 1, 2]; b = [3, 4, 5]
    E += [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]
    for i, k in enumerate(ks):
        chain = [a[i]] + list(range(nxt, nxt + k)) + [b[i]]; nxt += k
        for u, v in zip(chain, chain[1:]):
            E += [(min(u, v), max(u, v))] * 2
    return nxt, E
for ks in [(0,0,0), (1,1,1), (2,2,2), (3,3,3), (1,1,4), (0,0,6), (2,2,5)]:
    n, E = envelope(ks)
    p, nt, nR = pstar(n, E)
    print(f"envelope k={ks}: n={n}, tight cuts={nt}, valid R={nR}, p*={p:.6f} ~ {Fraction(p).limit_denominator(60)}, ratio 2-p*={2-p:.6f}")
