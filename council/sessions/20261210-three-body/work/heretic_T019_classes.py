# HERETIC T019 (A): is T* a function of topology at all?  Orbits sharing the same reduced syzygy class
# (up to S3, rotation, reversal) but with different T*.  This is the irreducible floor of ANY topological law.
import numpy as np
from collections import defaultdict
from heretic_T019_common import *
for name, data in [('Li-Liao 2017 (695)', load_liao()), ('Euler 2024 (6333 distinct T*)', load_euler())]:
    g = defaultdict(list)
    for r in data:
        if len(r['s']) == 0: continue
        g[canon(r['s'])].append(r)
    multi = {k: v for k, v in g.items() if len(v) > 1}
    print(f'== {name}: {len(data)} orbits, {len(g)} distinct reduced classes, {len(multi)} classes with >1 orbit ({sum(len(v) for v in multi.values())} orbits)')
    spreads = []
    for k, v in multi.items():
        T = np.array([r['Ts'] for r in v]); st = [r.get('nst', 0) for r in v]
        spreads.append(((T.max()-T.min())/T.min(), len(k), len(v), sorted(np.round(T, 3)), st))
    spreads.sort(key=lambda x: -x[0])
    rs = np.array([x[0] for x in spreads])
    if len(rs):
        print(f'   relative spread (max-min)/min within a class: median {np.median(rs)*100:.2f}%  90% {np.quantile(rs,.9)*100:.1f}%  max {rs.max()*100:.1f}%')
        nostut = [x for x in spreads if all(s == 0 for s in x[4])]
        if nostut and name.startswith('Euler'):
            r2 = np.array([x[0] for x in nostut]); print(f'   classes whose members are all stutter-free: {len(nostut)}; spread median {np.median(r2)*100:.2f}%  90% {np.quantile(r2,.9)*100:.1f}%  max {r2.max()*100:.1f}%')
            print('   largest stutter-free spreads:'); [print('     n_s', x[1], 'members', x[2], 'T*', x[3][:6]) for x in nostut[:8]]
        print('   largest spreads overall (n_s, #members, T*, stutters):')
        for x in spreads[:8]: print('    ', x[1], x[2], x[3][:6], x[4][:6])
