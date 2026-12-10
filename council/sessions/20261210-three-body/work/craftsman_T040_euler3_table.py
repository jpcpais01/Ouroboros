# CRAFTSMAN T040: Euler-set orbits whose CLASS has a 3-cycle in Stab (syzygy sequence s_{i+n/3} = sigma s_i):
# which of them are dynamical choreographies (sigma in Sym)?  Cross-check with the choreography catalogues.
import json, csv, numpy as np, collections, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from craftsman_T040_analyze import ename
W = __file__.rsplit('/', 1)[0]
C = [float(r['Tstar']) for r in csv.DictReader(open(W + '/data/sofia_chor462.csv'))]
C += [float(l.split()[3]) for l in open('/tmp/ffall/nontriv_180.txt')]
D = [json.loads(l) for l in open(W + '/data/craftsman_T040_symstab_euler3.jsonl')]
tab = collections.Counter()
for d in sorted(D, key=lambda d: d['key']):
    Ts = float(d['key'].split('_')[1])
    inC = min(abs(c - Ts) for c in C) < 6e-7   # key is T* rounded to 1e-6
    if d.get('bad'):
        print(f"T*={Ts:10.6f}  closure {d['closure']:.1e} (rejected)  in choreography catalogue: {inC}"); tab[('rejected', inC)] += 1; continue
    thr = max(1e-3, 5*d['closure'])
    sym = sorted(ename((tuple(e[1]), e[2], e[3])) for e in d['res'] if e[4] < thr) + ['id']
    sigma = any(n.startswith('sig') and not n.endswith('R') for n in sym)
    ok = len(d['red']) % 2 == 0
    print(f"T*={Ts:10.6f}  n_s={d['n_s']:3d}  |Sym|={len(sym):2d} |Stab|={len(d['stab']):2d}  sigma in Sym: {sigma!s:5}  in catalogue: {inC!s:5}  closure {d['closure']:.1e}" + ('' if ok else '  (odd n_s: extraction failed)'))
    tab[(sigma, inC)] += 1
print("\n(sigma in Sym, listed in chor462 or nontriv164): count ->", dict(tab))
