"""CRAFTSMAN T027: hierarchical value rho_H(x,u) (per root) against rho_CV(x) and rho_inf(x), CHP vertices.  Exact."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from collections import Counter
from craftsman_T027_htr import Inst, hier_value, tight_sets
from craftsman_T020_rhoinf_chp import rho_x, read_chp
path, n = sys.argv[1], int(sys.argv[2]); verbose = len(sys.argv) > 3
J = Counter()
for i, (edges, x) in enumerate(read_chp(path, n)):
    I = Inst(f"#{i}", n, edges, x)
    hv = [hier_value(I, u) for u in range(n)]
    assert all(a == b for a, b in hv)
    hv = [a for a, b in hv]
    r0 = rho_x(n, edges, x, False); ri = rho_x(n, edges, x, True) if any(v == 1 for v in x) else r0
    assert r0[0] == r0[1] and ri[0] == ri[1]
    # smallest number of support edges in the boundary of a tight set / of any set with odd boundary count
    k3 = []
    for u in range(n):
        ts = tight_sets(n, edges, x, u)
        k3.append(min([sum(1 for (a, b) in edges if ((S >> a) ^ (S >> b)) & 1) for S in ts if bin(S).count('1') < n - 1], default=None))
    J[(str(r0[0]), str(ri[0]), str(min(hv)), str(max(hv)))] += 1
    if verbose:
        print(f"#{i} dens={sorted(set(v.denominator for v in x))} rho_CV={r0[0]} rho_inf={ri[0]} rho_H per root={[str(h) for h in hv]} "
              f"min #support edges on a proper tight cut avoiding the root={k3}")
        print("     ", [(e, str(v)) for e, v in zip(edges, x)])
print(f"n={n}: (rho_CV, rho_inf, min_u rho_H, max_u rho_H): count")
for k, v in sorted(J.items()):
    print("   ", k, v)
