# CRAFTSMAN T018: summarize the Theorem C test (output of craftsman_T018_choreo.py).
import json, sys, numpy as np
from collections import Counter
W = __file__.rsplit('/', 1)[0]
for which in sys.argv[1:]:
    try: out = json.load(open(W + f'/data/craftsman_T018_choreo_{which}.json'))
    except FileNotFoundError: print(which, 'missing'); continue
    ok = [o for o in out if o['fix_err'] < 1e-6]
    print(f'\n[{which}] integrated {len(out)}; reliable (half-period Fix(R) error < 1e-6): {len(ok)}')
    isch = lambda o: o['choreo_res'] < 1e-5
    ch = [o for o in ok if isch(o)]; nch = [o for o in ok if not isch(o)]
    print(f'   choreographies by direct test (|q_sigma(i)(T/3)-q_i(0)|+|v..| < 1e-5): {len(ch)};  non-choreographies (res > 1e-5): {len(nch)}'
          f'; ambiguous res in [1e-5,1e-2]: {sum(1e-5 <= o["choreo_res"] < 1e-2 for o in ok)}')
    if which == 'sat':
        cat = Counter((int(o['key'].split('k=')[1].split('|')[0]) % 3, o['key'].endswith('ch=1'), isch(o)) for o in ok)
        print('   (k mod 3, catalogue choreo flag, our direct test) -> count:', sorted(cat.items()))
        kk = [(int(o['key'].split('k=')[1].split('|')[0]), o['n_s']) for o in ok]
        print('   n_s == 6k for', sum(n == 6*k for k, n in kk), 'of', len(kk))
    c3 = Counter((o['n_s'] % 3 == 0, o.get('shift3'), o.get('trg_odd'), o.get('cube_ok')) for o in ch)
    print('   choreographies: (n_s%3==0, syzygy seq invariant under shift n/3 + 3-cycle, tr g odd, |tr w|=t^3-3t) ->', dict(c3))
    print('   choreography n_s values:', sorted(Counter(o['n_s'] for o in ch).items())[:30])
    print('   tr g values (first 12):', sorted({int(o['trg']) for o in ch if 'trg' in o})[:12])
    c4 = Counter((o['n_s'] % 3 == 0, o.get('shift3')) for o in nch)
    print('   non-choreographies: (n_s%3==0, shift3) ->', dict(c4))
