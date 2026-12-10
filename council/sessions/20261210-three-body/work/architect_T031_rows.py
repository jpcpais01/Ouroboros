# ARCHITECT T031: every row of the B5 table (forward stabiliser H0, reversor types) -- which occur, and the smallest n_s.
# Classes are generated from primitive CF root necklaces alpha (digit sum <= 12): W = h_alpha^e, necklace alpha^e,
# e = order of phi(h_alpha) in S3 x Z2; then the syzygy sequence is built and its stabiliser computed combinatorially.
import sys
sys.path.insert(0, '.')
from intuitionist_T0xx_B3_classes import stab, digits
from architect_T031_stabformula import cfprod, ord2, necklaces, seq_from_necklace, iname, NAME
rows = {}
for al in necklaces(12):
    k = len(al); o = ord2(cfprod(al)); det = (-1) ** k
    e = o if det == 1 else (o if o % 2 == 0 else 2 * o)
    s = seq_from_necklace(al * e)
    assert s is not None and sorted(digits(s)[0]) == sorted(al * e)
    st = stab(s)
    H0 = NAME[(o, det)]
    assert sum(1 for x in st if x[2] == 0) == e
    rv = tuple(sorted(set(iname((p, m_)) for (p, m_, r) in st if r == 1)))
    key = (H0, rv); ns = len(s)
    if key not in rows or ns < rows[key][0]: rows[key] = (ns, al, ''.join(map(str, s)))
print(f"{len(rows)} rows realised (alpha digit sum <= 12):")
for (H0, rv), (ns, al, s) in sorted(rows.items(), key=lambda kv: (kv[1][0], kv[0])):
    print(f"  H0=<{H0}>  reversors {list(rv)!s:28s} min n_s={ns:3d}  alpha={al}  s={s if ns <= 24 else s[:24] + '...'}")
