# S3-invariant local law: T* ~ alpha*P + beta*R, P = #'passes' (s_{i-1},s_i,s_{i+1} all distinct),
# R = #'turns' (s_{i-1} = s_{i+1}) in the reduced cyclic syzygy sequence. Also longer-range (k-block) versions.
import csv, numpy as np, itertools
from heretic_T0xx_syzygy import syz
rows = list(csv.DictReader(open('heretic_liao2017.csv')))
T = np.array([float(r['Tstar']) for r in rows]); L = np.array([len(r['word']) for r in rows], float)
seqs = [syz(r['word'], 'P') for r in rows]
def turnpass(s):
    n = len(s); P = sum(1 for i in range(n) if s[i-1] != s[(i+1) % n]); return P, n - P
TP = np.array([turnpass(s) for s in seqs], float)
def fit(name, X):
    c, *_ = np.linalg.lstsq(X, T, rcond=None); rel = (T - X @ c) / T
    print(f'{name:34s} coef={np.round(c,4)} rms={np.sqrt(np.mean(rel**2)):.5f} max={np.abs(rel).max():.4f}')
    return c, rel
fit('T* ~ c L_f', L[:, None])
fit('T* ~ c n_s', TP.sum(1)[:, None])
c, rel = fit('T* ~ a P + b R', TP)
fit('T* ~ a P + b R + d', np.c_[TP, np.ones(len(T))])
print('R/n_s range', (TP[:,1]/TP.sum(1)).min(), (TP[:,1]/TP.sum(1)).max())
# turn-pass sequence as a binary word: next level = runs. Code each position by t/p, count k-blocks (cyclic)
def tp_word(s):
    n = len(s); return ''.join('p' if s[i-1] != s[(i+1) % n] else 't' for i in range(n))
for k in (2, 3, 4):
    blocks = [''.join(b) for b in itertools.product('pt', repeat=k)]
    X = np.array([[sum(1 for i in range(len(w)) if (w+w)[i:i+k] == b) for b in blocks] for w in map(tp_word, seqs)], float)
    keep = X.sum(0) > 0
    fit(f'T* ~ sum over {k}-blocks of t/p', X[:, keep])
worst = np.argsort(-np.abs(rel))[:6]
for i in worst:
    print(rows[i]['cls'], rows[i]['n'], 'T*=%.3f' % T[i], 'P,R=', TP[i], 'rel %.4f' % rel[i], tp_word(seqs[i])[:60])
np.save('heretic_T0xx_turnpass.npy', np.c_[T, L, TP])
# held-out check of the k-block refinements (half/half split)
rng = np.random.default_rng(0); idx = rng.permutation(len(T)); A, B = idx[::2], idx[1::2]
for k in (1, 2, 3, 4):
    blocks = [''.join(b) for b in itertools.product('pt', repeat=k)]
    X = np.array([[sum(1 for i in range(len(w)) if (w+w)[i:i+k] == b) for b in blocks] for w in map(tp_word, seqs)], float)
    X = X[:, X.sum(0) > 0]; res = []
    for tr, te in ((A, B), (B, A)):
        c, *_ = np.linalg.lstsq(X[tr], T[tr], rcond=None); rel = (T[te] - X[te] @ c) / T[te]; res.append(np.sqrt(np.mean(rel ** 2)))
    print(f'held-out rms, {k}-blocks: {res[0]:.4f} / {res[1]:.4f}')
