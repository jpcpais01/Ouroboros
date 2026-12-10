"""Run-length ('case run') model for the Li-Liao 2017 catalogue.
For a word that alternates between {a,A} and {b,B} letters, the data is the cyclic
binary sequence of cases (upper/lower); decompose it into maximal cyclic runs.
Model: T* = sum over runs f(run length)."""
import json, os, numpy as np, collections
here = os.path.dirname(os.path.abspath(__file__))
D = [p for p in json.load(open(os.path.join(here, 'data/liliao2017.json'))) if p['word'] and len(p['word']) == p['Lf']]
def alternating(w):
    n = len(w); return all(w[i].lower() != w[(i+1) % n].lower() for i in range(n))
def runs(w):
    c = [x.isupper() for x in w]; n = len(c)
    if all(c) or not any(c): return [n]
    # rotate to start of a run
    s = next(i for i in range(n) if c[i] != c[i-1])
    c = c[s:] + c[:s]
    out = []; k = 1
    for i in range(1, n):
        if c[i] == c[i-1]: k += 1
        else: out.append(k); k = 1
    out.append(k); return out
A = [p for p in D if alternating(p['word'])]
N = [p for p in D if not alternating(p['word'])]
print('alternating', len(A), 'non-alternating', len(N))
R = [runs(p['word']) for p in A]
K = sorted(set(k for r in R for k in r))
print('run lengths occurring:', K, collections.Counter(k for r in R for k in r))
X = np.array([[r.count(k) for k in K] for r in R], float)
Ts = np.array([p['Tstar'] for p in A])
c, *_ = np.linalg.lstsq(X, Ts, rcond=None)
e = Ts - X @ c
print('f(k):', {k: round(v, 4) for k, v in zip(K, c)})
print('f(k)/k:', {k: round(v/k, 4) for k, v in zip(K, c)})
print('rms resid %.4f max %.4f  rel rms %.5f' % (np.sqrt((e**2).mean()), abs(e).max(), np.sqrt(((e/Ts)**2).mean())))
o = np.argsort(-abs(e))
for i in o[:12]:
    p = A[i]; print('  worst', p['cls'], p['num'], 'T*=%.3f pred=%.3f' % (Ts[i], Ts[i]-e[i]), collections.Counter(R[i]), p['word'][:60])
json.dump(dict(K=K, f=list(c)), open(os.path.join(here, 'data/craftsman_T002_runfit.json'), 'w'))
