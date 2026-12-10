# CRAFTSMAN T040: Euler set (Hristov-Hristova, T*<70): multiplicity in the slice (1 = type I, 2 = type II) vs the
# class stabiliser |Stab(c)| computed from the catalogue's own syzygy string (Intuitionist's stab = Corollary S).
# Type II orbits have Sym = {id, (ij)R} (one reversor, |Sym|=2) unless they have an extra symmetry not visible in the slice.
import sys, collections, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from intuitionist_T0xx_B3_classes import stab
from craftsman_T040_symstab import reduce_cyclic, ename
rows = [l.split() for l in open('/tmp/sofia/e_100_12431.txt')]
syz = [l.split()[0] for l in open('/tmp/sofia/e_syz_12431.txt')]
orb = collections.defaultdict(list)
for (vx, vy, T, Ts), st in zip(rows, syz): orb[round(float(Ts), 6)].append((float(vx), float(vy), float(T), st))
tab = collections.Counter(); ex = collections.defaultdict(list)
for Ts, L in sorted(orb.items()):
    q = [int(c) - 1 for c in L[0][3]]; q = q[:-1] if q[0] == q[-1] else q
    r = reduce_cyclic(q)
    if len(r) < 2: tab[(len(L), 'trivial')] += 1; continue
    st = stab(tuple(r)); names = tuple(sorted(ename(p, -1 if m else 1, rv) for p, m, rv in st))
    tab[(len(L), len(st))] += 1; ex[(len(L), len(st), names)].append((Ts, len(r), L[0][:3]))
print("(multiplicity in slice, |Stab(c)|): count")
for k, v in sorted(tab.items(), key=lambda kv: str(kv[0])): print("  ", k, v)
print("\nby stabiliser type (mult, |Stab|, elements): count, smallest T* examples (T*, n_s, vx, vy, T)")
for k, v in sorted(ex.items(), key=lambda kv: (kv[0][0], kv[0][1])):
    print("  ", k[0], k[1], k[2], len(v), [(round(a, 4), b, tuple(round(x, 10) for x in c)) for a, b, c in v[:3]])
