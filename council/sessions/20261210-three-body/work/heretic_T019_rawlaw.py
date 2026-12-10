# HERETIC T019 (E2): the law on the RAW (realized) syzygy sequence instead of the homotopy class.
# Each raw syzygy i gets a local type from (s_{i-1}, s_i, s_{i+1}):  pass (x y z), turn (x y x), stutter-adjacent
# (s_i equals a neighbour).  Then turn runs of the raw sequence are given the Kepler shape.
import numpy as np
from collections import Counter
from heretic_T019_common import *
from heretic_T019_kepler_runs import F
eu = load_euler()
print('Euler orbits whose reduced class is EMPTY (homotopically trivial, all syzygies cancel):', sum(1 for r in eu if len(r['s']) == 0),
      ' with P=0 (peripheral):', sum(1 for r in eu if len(r['s']) and digits(r['s']) is None))
for r in eu:
    if len(r['s']) == 0: print('   trivial class: T*=%.4f raw n=%d raw=%s' % (r['Ts'], len(r['raw']), ''.join(map(str, r['raw']))[:60]))
def rawfeat(raw):
    n = len(raw); typ = Counter()
    for i in range(n):
        a, b, c = raw[i-1], raw[i], raw[(i+1) % n]
        if a == b or b == c: typ['S'] += 1
        elif a == c: typ['R'] += 1
        else: typ['P'] += 1
    return typ
rows = []
for r in eu:
    t = rawfeat(r['raw']); d = digits(r['s'])
    g = sum(F(x)-F(1) for x, p in d) if d else 0.0
    par = sum(1 for x, p in d if x >= 3 and x % 2) if d else 0
    Pd = len(d) if d else 0
    rows.append([r['Ts'], t['P'], t['R'], t['S'], Pd, g, par, r['nst'], len(r['s'])])
A = np.array(rows, float); y = A[:, 0]; ms = A[:, 7] > 0
def rep(name, X, mask=None):
    c, *_ = np.linalg.lstsq(X, y, rcond=None); e = (X@c-y)/y
    print(f'{name:60s} coef {np.round(c,4)}  all {np.sqrt(np.mean(e**2))*100:5.2f}%  stutter-free {np.sqrt(np.mean(e[~ms]**2))*100:5.2f}%  stutter {np.sqrt(np.mean(e[ms]**2))*100:5.2f}%')
rep('raw local types  P_raw, R_raw, S_raw', A[:, 1:4])
rep('raw count n_raw only', (A[:, 1]+A[:, 2]+A[:, 3])[:, None])
rep('reduced two-cost P,R (no stutter term)', np.c_[A[:, 4], A[:, 8]-A[:, 4]])
rep('reduced Kepler law (c1*P + g*K + parity) + sigma*removed', np.c_[A[:, 4], A[:, 5], A[:, 6], A[:, 7]])
