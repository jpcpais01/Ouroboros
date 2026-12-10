# Do long runs of turns (tight binary winding) get cheaper per syzygy, toward the Kepler floor pi/4?
import csv, numpy as np, re, collections
from heretic_T0xx_syzygy import syz
rows = list(csv.DictReader(open('heretic_liao2017.csv')))
T = np.array([float(r['Tstar']) for r in rows])
def tp(s):
    n = len(s); return ''.join('p' if s[i-1] != s[(i+1) % n] else 't' for i in range(n))
W = [tp(syz(r['word'], 'P')) for r in rows]
def runs(w):
    if 'p' not in w: return [len(w)]
    k = w.index('p'); w = w[k:] + w[:k]
    return [len(x) for x in re.findall(r't+', w)]
cnt = collections.Counter(x for w in W for x in runs(w)); print('turn-run length histogram:', dict(sorted(cnt.items())))
K = max(cnt)
X = np.array([[w.count('p')] + [sum(1 for x in runs(w) if x == k) for k in range(1, K + 1)] for w in W], float)
keep = X.sum(0) > 0
c, *_ = np.linalg.lstsq(X[:, keep], T, rcond=None); rel = (T - X[:, keep] @ c) / T
labels = ['pass'] + [f'run{k}' for k in range(1, K + 1)]
labels = [l for l, k in zip(labels, keep) if k]
print('rms %.4f' % np.sqrt(np.mean(rel ** 2)))
for l, v in zip(labels, c):
    k = int(l[3:]) if l.startswith('run') else 1
    print(f'{l:6s} cost {v:8.4f}  per turn {v / k:.4f}')
print('Kepler floor per turn pi/4 = %.4f' % (np.pi / 4))
