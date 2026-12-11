# SKEPTIC T041: check-the-check for craftsman_T027_htr_verify.py: the verifier validates each line; does the set of lines
# COVER every root u and every extreme d of {0<=d<=x on delta(u), d(delta(u))=mu}, and is the flag 'hier' true on every line?
import sys, json, gzip, itertools
from fractions import Fraction as Fr
from collections import defaultdict, Counter
def extreme(xs, mu):
    out = set(); k = len(xs)
    for frac in range(k):
        others = [i for i in range(k) if i != frac]
        for pat in itertools.product((0, 1), repeat=k - 1):
            d = [Fr(0)] * k
            for i, p in zip(others, pat): d[i] = xs[i] * p
            r = mu - sum(d)
            if 0 <= r <= xs[frac]:
                d[frac] = r; out.add(tuple(d))
    return out
for path in sys.argv[1:]:
    op = gzip.open if path.endswith('.gz') else open
    inst = defaultdict(lambda: defaultdict(set)); hier = Counter(); meta = {}
    for line in op(path, 'rt'):
        c = json.loads(line); key = (c['n'], tuple(map(tuple, c['edges'])), tuple(c['x']))
        hier[c['hier']] += 1; meta[key] = c
        inst[key][(c['u'], c['mu'])].add(tuple(Fr(v) for v in c['d']))
    miss = 0; extra = 0; roots_missing = 0; pairs = 0
    for key, dd in inst.items():
        n, edges, x = key; x = [Fr(v) for v in x]
        mus = set(m for (_, m) in dd)
        for u in range(n):
            xs = [x[k] for k, e in enumerate(edges) if u in e and x[k] > 0]
            idx0 = [k for k, e in enumerate(edges) if u in e]
            for m in mus:
                if (u, m) not in dd: roots_missing += 1; continue
                want = extreme([x[k] for k in idx0], Fr(m)); got = dd[(u, m)]
                pairs += len(got); miss += len(want - got); extra += len(got - want)
    print(f"{path}: instances {len(inst)}, hier flags {dict(hier)}, (u,mu) missing {roots_missing}, extreme d missing {miss}, lines with non-extreme d {extra}, d checked {pairs}")
