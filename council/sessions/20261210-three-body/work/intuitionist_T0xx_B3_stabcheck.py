# Combinatorial (topological) check of Corollary B5 on all classes with n_s <= 14:
# Stab(c) in G^ = (S3 x <m>) x <rev>; H0 = time-preserving part must be cyclic; every reversor (g,-1) must have
# g an involution of G with g != id and g not a 3-cycle/rotoreflection, and g must invert H0 by conjugation.
import itertools, collections
from intuitionist_T0xx_B3_classes import stab, segs, rotations, nonstutter_cyclic, digits, sign
def compose(p, q): return tuple(p[q[i]] for i in range(3))     # p after q
def mul(x, y): return (compose(x[0], y[0]), x[1] ^ y[1])        # G = S3 x Z2 (m central)
def inv(x):
    p = x[0]; ip = [0]*3
    for i in range(3): ip[p[i]] = i
    return (tuple(ip), x[1])
ID = ((0, 1, 2), 0)
def order(x):
    k, y = 1, x
    while y != ID: y = mul(y, x); k += 1
    return k
def name(x):
    p, mm = x
    nfix = sum(p[i] == i for i in range(3))
    base = 'id' if nfix == 3 else ('(ij)' if nfix == 1 else 'sigma')
    return base + ('m' if mm else '')
types = collections.Counter(); bad = 0; total = 0
for n in range(2, 15, 2):
    seen = set()
    for s in nonstutter_cyclic(n):
        key = min(tuple(x) for x in rotations(segs(s)))
        if key in seen: continue
        seen.add(key)
        if digits(s) is None: continue          # peripheral (all turns) excluded
        # primitive classes only (the stabiliser of a power is that of its root)
        if any(n % d == 0 and d < n and tuple(s) == tuple(s[d:] + s[:d]) and d % 2 == 0 for d in range(1, n)): continue
        total += 1
        st = stab(s)
        H0 = [(p, mm) for (p, mm, r) in st if r == 0]
        Rv = [(p, mm) for (p, mm, r) in st if r == 1]
        ok = any(order(h) == len(H0) for h in H0)                      # cyclic
        for g in Rv:
            ok &= order(g) == 2                                        # involution (excludes id, sigma, sigma m)
            ok &= all(mul(mul(g, h), inv(g)) == inv(h) for h in H0)    # inverts H0
        if not ok: bad += 1; print("VIOLATION", s, st)
        t = (tuple(sorted(name(h) for h in H0)), tuple(sorted(set(name(g) for g in Rv))))
        types[t] += 1
print(f"primitive admissible classes with n_s <= 14 (up to rotation): {total}; violations of B5: {bad}")
for t, c in sorted(types.items(), key=lambda kv: -kv[1]):
    print(f"  H0 = {t[0]!s:40s} reversor types {t[1]!s:22s}: {c}")
