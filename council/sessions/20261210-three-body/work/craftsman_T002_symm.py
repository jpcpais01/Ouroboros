"""Which word symmetries hold for each Li-Liao 2017 orbit (cyclic words)?
Operations: R reverse, C case swap (a<->A,b<->B), S letter swap (a<->b, A<->B); group of order 8.
Also: alternation statistics, parity of Lf, exponent sums (abelianisation)."""
import json, os, itertools, collections
here = os.path.dirname(os.path.abspath(__file__))
D = [p for p in json.load(open(os.path.join(here, 'data/liliao2017.json'))) if p['word'] and len(p['word']) == p['Lf']]
C = str.maketrans('abAB', 'ABab'); S = str.maketrans('abAB', 'baBA')
def ops(w):
    out = {}
    for r, c, s in itertools.product([0, 1], repeat=3):
        x = w[::-1] if r else w
        if c: x = x.translate(C)
        if s: x = x.translate(S)
        out[('R' if r else '') + ('C' if c else '') + ('S' if s else '') or 'id'] = x
    return out
def cyc_eq(u, v): return len(u) == len(v) and u in v + v
stab = collections.Counter(); ab = collections.Counter(); par = collections.Counter()
for p in D:
    w = p['word']; st = tuple(k for k, x in ops(w).items() if cyc_eq(x, w))
    stab[(p['cls'], st)] += 1
    ea = w.count('a') - w.count('A'); eb = w.count('b') - w.count('B')
    ab[(ea, eb)] += 1; par[(p['Lf'] % 4, w[0], w[-1])] += 1
for k, v in sorted(stab.items()): print(k, v)
print('abelianisation (exp sum a, exp sum b):', dict(ab))
print('(Lf mod 4, first, last letter):', dict(par))
