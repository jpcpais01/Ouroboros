# CRAFTSMAN T040: robust Sym-vs-Stab table.  Two thresholds for "symmetric": tA = max(1e-3, 5*closure) and
# tB = min(1e-2, max(1e-3, 30*closure)).  Orbits whose verdict differs between tA and tB are listed as ambiguous
# (closure-limited); the table counts orbits whose verdict is the same under both.
import json, sys, collections, numpy as np
W = __file__.rsplit('/', 1)[0]
def ename(k):
    p, det, rev = k; nfix = sum(p[i] == i for i in range(3))
    return ('id' if nfix == 3 else '(ij)' if nfix == 1 else 'sig') + ('m' if det == -1 else '') + ('R' if rev else '')
def inv(k): return (tuple(int(np.argsort(k[0])[i]) for i in range(3)), k[1], k[2])
def verdict(d, thr):
    sk = set((tuple(k[0]), k[1], k[2]) for k in d['stabkeys'])
    allowed = set(tuple(e[1]) for e in d['res']) | {(0, 1, 2)}
    sk = set(k for k in sk if k[0] in allowed)
    sym = {((0, 1, 2), 1, 0)} | set((tuple(e[1]), e[2], e[3]) for e in d['res'] if e[4] < thr)
    sub = sym <= sk or set(inv(k) for k in sym) <= sk
    st = 'Sym=Stab' if sub and len(sym) == len(sk) else 'Sym<Stab' if sub else 'NOT SUBSET'
    return st, len(sym), len(sk), tuple(sorted(ename(k) for k in sym))
for name in sys.argv[1:]:
    D = [json.loads(l) for l in open(W + f'/data/craftsman_T040_symstab_{name}.jsonl')]
    bad = [d for d in D if d.get('bad')]; D = [d for d in D if not d.get('bad')]
    tab = collections.Counter(); amb = []; odd = 0; triv = 0; ex = collections.defaultdict(list)
    for d in D:
        if d['n_s'] < 2: triv += 1; continue
        if d['n_s'] % 2: odd += 1; continue
        c = d['closure']; vA = verdict(d, max(1e-3, 5*c)); vB = verdict(d, min(1e-2, max(1e-3, 30*c)))
        cls = d['key'].split('_')[0]
        if d['key'].startswith('E_'): cls = 'Euler(sigma in Stab)'
        if vA[:3] != vB[:3]: amb.append((d['key'], f"closure {c:.1e}", vA[:3], vB[:3])); continue
        tab[(cls,) + vA[:3]] += 1; ex[(cls,) + vA[:3]].append(d['key'])
    print(f"== {name}: {len(D)+len(bad)} orbits; rejected (closure > 1e-3): {len(bad)}; odd n_s: {odd}; trivial class: {triv}; ambiguous: {len(amb)}")
    for k, v in sorted(tab.items()): print(f"   {k[0]:22s} {k[1]:10s} |Sym|={k[2]:2d} |Stab|={k[3]:2d}: {v}" + (f"   e.g. {ex[k][:6]}" if k[1] != 'Sym=Stab' else ''))
    for a in amb: print("   ambiguous:", a)
