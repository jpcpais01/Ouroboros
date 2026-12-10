# CRAFTSMAN T018: compare Z2 x reversal-invariant vertex laws on the unequal-mass catalogue (and m3=1).
# Vertex classes: middle body (3 or 1/2) x local type (pass; turn around c12; turn around c13/c23).
# Models are sums of per-vertex costs over classes; 10-fold CV relative rms (all orbits / n_s>=40).
import csv, sys, re, numpy as np
W = __file__.rsplit('/', 1)[0]; sys.path.insert(0, W)
from heretic_T0xx_syzygy import syz as word2syz
rows = [r for r in csv.DictReader(open(W + '/data/liao2018_unequal_mass.csv')) if not re.search('aA|Aa|bB|Bb', r['word'])]
eq = list(csv.DictReader(open(W + '/data/liao2017_equal_mass.csv')))
for r in eq: r['m3'] = '1'
def vclass(word):
    s = word2syz(word, 'P'); n = len(s); c = dict(P3=0, P12=0, T12=0, T3c13=0, T12c13=0)
    for i in range(n):
        a, b, d = s[(i-1) % n], s[i], s[(i+1) % n]
        if a != d: c['P3' if b == 3 else 'P12'] += 1
        elif {a, b} == {1, 2}: c['T12'] += 1
        elif b == 3: c['T3c13'] += 1
        else: c['T12c13'] += 1
    return c, n
MODELS = {
  'Lf (=n_s - m_3)':           lambda c: [c['P12']+c['T12']+c['T12c13']],
  'n_s':                       lambda c: [sum(c.values())],
  'pass/turn (2)':             lambda c: [c['P3']+c['P12'], c['T12']+c['T3c13']+c['T12c13']],
  'middle body (2)':           lambda c: [c['P3']+c['T3c13'], c['P12']+c['T12']+c['T12c13']],
  'turn corner (3)':           lambda c: [c['P3']+c['P12'], c['T12'], c['T3c13']+c['T12c13']],
  'middle x pass/turn (4)':    lambda c: [c['P3'], c['P12'], c['T3c13'], c['T12']+c['T12c13']],
  'all 5 vertex classes':      lambda c: [c['P3'], c['P12'], c['T12'], c['T3c13'], c['T12c13']],
}
def fitcv(X, y, long, k=10):
    keep = X.sum(0) > 0; X = X[:, keep]
    idx = np.random.default_rng(0).permutation(len(y)); err = np.zeros(len(y))
    for f in range(k):
        te = idx[f::k]; tr = np.setdiff1d(idx, te)
        c, *_ = np.linalg.lstsq(X[tr], y[tr], rcond=1e-10); err[te] = (X[te] @ c - y[te]) / y[te]
    c, *_ = np.linalg.lstsq(X, y, rcond=None); full = np.full(len(keep), np.nan); full[keep] = c
    return np.sqrt(np.mean(err**2))*100, np.sqrt(np.mean(err[long]**2))*100, full
kep = lambda ma, mb: np.pi*(ma*mb)**1.5/np.sqrt(2*(ma+mb))
for m3 in ['0.5', '0.75', '1', '2', '4', '5']:
    rs = [r for r in (eq if m3 == '1' else rows) if r['m3'] == m3]
    C = [vclass(r['word']) for r in rs]; y = np.array([float(r['Tstar']) for r in rs]); long = np.array([n >= 40 for c, n in C])
    tot = {k: sum(c[k] for c, n in C) for k in C[0][0]}
    print(f'\nm3={m3}  N={len(rs)}  vertex-class totals {tot}   K12=pi/2={np.pi/2:.4f}  K13={kep(1,float(m3)):.4f}')
    for name, f in MODELS.items():
        X = np.array([f(c) for c, n in C], float); e, el, coef = fitcv(X, y, long)
        print(f'   {name:26s} CV {e:6.2f}%  long {el:6.2f}%   coef {np.round(coef, 4)}')
