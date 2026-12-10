# CRAFTSMAN T018 breakout B2(ii): the pass/turn law on the Li-Jing-Liao 2018 unequal-mass catalogue
# (m1=m2=1, m3 in {0.5,0.75,2,4,5,8,10}; data/liao2018_unequal_mass.csv, built by craftsman_T018_parse_unequal.py).
# Syzygy sequence from the word with Heretic's convention P (a->13, A->31, b->23, B->32), checked below by direct
# integration of a sample. With m3 != 1 the symmetry is Z2 (1<->2) x reversal, so vertex types split:
#   P3  : pass, body 3 in the middle            P12 : pass, body 1 or 2 in the middle
#   R12 : turn around the c12 collision         R3  : turn, body 3 in middle (around c13/c23)
#   R13 : turn, body 1/2 in the middle with 3 on both sides (around c13/c23)
import csv, sys, numpy as np
from collections import defaultdict
W = __file__.rsplit('/', 1)[0]; sys.path.insert(0, W)
from heretic_T0xx_syzygy import syz as word2syz
rows = list(csv.DictReader(open(W + '/data/liao2018_unequal_mass.csv')))
eq = list(csv.DictReader(open(W + '/data/liao2017_equal_mass.csv')))
for r in eq: r['m3'] = '1'
def counts(word):
    s = word2syz(word, 'P'); n = len(s); c = defaultdict(int)
    for i in range(n):
        a, b, d = s[(i-1) % n], s[i], s[(i+1) % n]
        if a != d: c['P3' if b == 3 else 'P12'] += 1
        elif {a, b} == {1, 2}: c['R12'] += 1
        elif b == 3: c['R3'] += 1
        else: c['R13'] += 1
    return c, n
TYPES = ['P3', 'P12', 'R12', 'R3', 'R13']
def cv(X, y, k=10, seed=0):
    idx = np.random.default_rng(seed).permutation(len(y)); err = np.zeros(len(y))
    for f in range(k):
        te = idx[f::k]; tr = np.setdiff1d(idx, te)
        keep = X[tr].sum(0) > 0
        c, *_ = np.linalg.lstsq(X[tr][:, keep], y[tr], rcond=None)
        err[te] = (X[te][:, keep] @ c - y[te]) / y[te]
    return np.sqrt(np.mean(err**2))*100
kep = lambda ma, mb: np.pi*(ma*mb)**1.5/np.sqrt(2*(ma+mb))
print(f"{'m3':>5s} {'N':>4s} | {'Lf law':>7s} {'n_s law':>7s} {'P/R':>6s} {'5-type':>6s} (10-fold CV rel rms %) | alpha    beta   | P3      P12     R12     R3      R13     (counts of R12,R3,R13) | K12=pi/2  K13")
summary = []
for m3 in ['0.5', '0.75', '1', '2', '4', '5', '8', '10']:
    rs = [r for r in (eq if m3 == '1' else rows) if r['m3'] == m3]
    C = [counts(r['word']) for r in rs]
    y = np.array([float(r['Tstar']) for r in rs]); Lf = np.array([float(r['Lf']) for r in rs])
    X5 = np.array([[c[t] for t in TYPES] for c, n in C], float); ns = np.array([n for c, n in C], float)
    X2 = np.c_[X5[:, 0]+X5[:, 1], X5[:, 2:].sum(1)]
    c2, *_ = np.linalg.lstsq(X2, y, rcond=None)
    keep = X5.sum(0) > 0; c5 = np.full(5, np.nan); c5[keep], *_ = np.linalg.lstsq(X5[:, keep], y, rcond=None)
    print(f"{m3:>5s} {len(y):4d} | {cv(Lf[:,None],y):7.2f} {cv(ns[:,None],y):7.2f} {cv(X2,y):6.2f} {cv(X5,y):6.2f}          | {c2[0]:.4f} {c2[1]:.4f} | " +
          ' '.join(f'{x:7.4f}' for x in c5) + f" ({int(X5[:,2].sum())},{int(X5[:,3].sum())},{int(X5[:,4].sum())}) | {np.pi/2:.4f} {kep(1,float(m3)):.4f}")
    summary.append((float(m3), c2, c5))
np.save(W + '/data/craftsman_T018_unequal_coeffs.npy', np.array([[m, *c2, *c5] for m, c2, c5 in summary]))
