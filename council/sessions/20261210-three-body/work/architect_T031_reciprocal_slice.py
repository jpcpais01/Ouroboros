# ARCHITECT T031: in the model, Euler-slice classes (some ((ij),-1) in Stab) = reciprocal classes (phi_R), and
# mirror-type reversors ((m or (ij)m), -1) = phi_A classes.  Test on the digit necklace: reversal of the
# alternating L/R run necklace: r[0]=d[L-1] carries the opposite letter to d[0], so a match r = rot(d, j) keeps the
# letters iff j is ODD (phi_A: w ~ w^rev) and swaps L<->R iff j is EVEN (phi_R, reciprocal: w ~ bar(w)^rev).  Compare with the Intuitionist's combinatorial stabiliser, all primitive classes n_s <= 14.
import sys, collections
sys.path.insert(0, '.')
from intuitionist_T0xx_B3_classes import stab, segs, rotations, nonstutter_cyclic, digits
def iname(p, m_):
    nfix = sum(p[i] == i for i in range(3))
    return ('id' if nfix == 3 else ('(ij)' if nfix == 1 else 'sigma')) + ('m' if m_ else '')
tab = collections.Counter(); total = 0
for n in range(2, 15, 2):
    seen = set()
    for s in nonstutter_cyclic(n):
        key = min(tuple(x) for x in rotations(segs(s)))
        if key in seen: continue
        seen.add(key)
        dg = digits(s)
        if dg is None: continue
        if any(n % d == 0 and d < n and tuple(s) == tuple(s[d:] + s[:d]) and d % 2 == 0 for d in range(1, n)): continue
        total += 1
        d = list(dg[0]); r = d[::-1]; L = len(d)
        odd = any(r == d[j:] + d[:j] for j in range(1, L, 2))
        even = any(r == d[j:] + d[:j] for j in range(0, L, 2))
        Rv = set(iname(p, m_) for (p, m_, rr) in stab(s) if rr == 1)
        hol = '(ij)' in Rv; anti = bool(Rv & {'idm', '(ij)m'})
        tab[(odd, hol, even, anti)] += 1
print("primitive admissible classes n_s<=14:", total)
print("(odd-shift reversal, has (ij) reversor, even-shift reversal, has mirror-type reversor): count")
for k, v in sorted(tab.items(), key=lambda kv: -kv[1]): print("  ", k, v)
agree1 = sum(v for k, v in tab.items() if k[0] == k[1]); agree2 = sum(v for k, v in tab.items() if k[2] == k[3])
a1 = sum(v for k, v in tab.items() if k[2] == k[1]); a2 = sum(v for k, v in tab.items() if k[0] == k[3])
print(f"phi_R (even shift) <=> holomorphic (ij) reversor [Euler slice]: {a1}/{total};  phi_A (odd shift) <=> mirror-type reversor: {a2}/{total}")
