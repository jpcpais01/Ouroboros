# CRAFTSMAN T040: analyse the Sym-vs-Stab scans (data/craftsman_T040_symstab_<set>.jsonl).
import json, sys, collections, numpy as np
W = __file__.rsplit('/', 1)[0]
THR = 1e-3
def load(name):
    return [json.loads(l) for l in open(W + f'/data/craftsman_T040_symstab_{name}.jsonl')]
def analyse(name, verbose=False):
    D = load(name); bad = [d for d in D if d.get('bad')]; D = [d for d in D if not d.get('bad')]
    symres, nonres = [], []
    tab = collections.Counter(); viol = []; defic = collections.defaultdict(list)
    for d in D:
        if d['n_s'] < 2: tab['trivial class'] += 1; continue
        sk = set((tuple(k[0]), k[1], k[2]) for k in d['stabkeys'])
        # mass-preserving restriction of Stab: only perms that appear in the scan
        allowed = set(e[1] and tuple(e[1]) for e in d['res']) | {(0, 1, 2)}
        sk = set(k for k in sk if k[0] in allowed)
        sym = {((0, 1, 2), 1, 0)}
        thr = max(THR, 5*d['closure'])          # symmetric residuals sit at 1-5x closure; non-symmetric >= 3e-3
        amb = any(thr/3 < e[4] < 3*thr for e in d['res'])
        if amb: tab['ambiguous (a residual within 3x of threshold)'] += 1
        for e in d['res']:
            (symres if e[4] < thr else nonres).append(e[4])
            if e[4] < thr: sym.add((tuple(e[1]), e[2], e[3]))
        # Sym computed with p in "new i := old p[i]" convention; Stab from labels: compare as sets up to inversion
        inv = lambda k: (tuple(int(np.argsort(k[0])[i]) for i in range(3)), k[1], k[2])
        symI = set(inv(k) for k in sym)
        sub = sym <= sk or symI <= sk
        cls = d['key'].split('_')[0] if not d['key'].startswith('E_') else ('E-s3' if d['key'].endswith('s31') else 'E')
        name_s = tuple(sorted(n for n in [ename(k) for k in sym]))
        if len(d['red']) % 2: tab['odd reduced count (syzygy extraction failed)'] += 1; continue
        if not sub: viol.append((d['key'], sorted(sym), sorted(sk)))
        st = 'Sym=Stab' if len(sym) == len(sk) and sub else ('Sym<Stab' if sub else 'NOT SUBSET')
        tab[(cls, st, len(sym), len(sk))] += 1
        if st != 'Sym=Stab': defic[cls].append((d['key'], len(sym), len(sk), d['n_s'], round(d['closure'], 12)))
    print(f"== {name}: {len(D)} orbits integrated ({len(bad)} rejected: closure>1e-3)")
    print(f"   residual gap: symmetric elements max {max(symres):.2e} (n={len(symres)}), non-symmetric min {min(nonres):.2e}")
    for k, v in sorted(tab.items(), key=lambda kv: str(kv[0])): print("   ", k, v)
    if viol: print("   VIOLATIONS of Sym <= Stab:", viol[:5])
    if verbose:
        for c, L in defic.items(): print("   deficient", c, len(L), L[:8])
    return symres, nonres
def ename(k):
    p, det, rev = k; nfix = sum(p[i] == i for i in range(3))
    return ('id' if nfix == 3 else '(ij)' if nfix == 1 else 'sig') + ('m' if det == -1 else '') + ('R' if rev else '')
if __name__ == '__main__':
    for n in sys.argv[1:]: analyse(n, verbose=True)
