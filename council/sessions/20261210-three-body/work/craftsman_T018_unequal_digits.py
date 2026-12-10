# CRAFTSMAN T018: unequal masses, digit (turn-run) structure. A maximal run of k consecutive turns winds around one
# binary corner c_xy; it is the partial quotient a = k+1. Fit free per-digit costs c(a, corner) per mass ratio.
import csv, sys, re, numpy as np
from collections import defaultdict, Counter
W = __file__.rsplit('/', 1)[0]; sys.path.insert(0, W)
from heretic_T0xx_syzygy import syz as word2syz
rows = list(csv.DictReader(open(W + '/data/liao2018_unequal_mass.csv')))
eq = list(csv.DictReader(open(W + '/data/liao2017_equal_mass.csv')))
for r in eq: r['m3'] = '1'
unred = [r for r in rows if re.search('aA|Aa|bB|Bb', r['word'])]
print('excluded (word not freely reduced):', [(r['cls'], r['n'], r['m3'], r['word']) for r in unred])
rows = [r for r in rows if r not in unred]
def digits(word):
    s = word2syz(word, 'P'); n = len(s)
    turn = [s[(i-1) % n] == s[(i+1) % n] for i in range(n)]
    if all(turn): return [('all-turn', n)]
    start = next(i for i in range(n) if not turn[i])     # a pass
    out = []; i = 0
    while i < n:
        j = (start+i) % n; k = 1                          # pass at j, then count following turns
        while not turn[(start+i+k) % n] if False else (i+k < n and turn[(start+i+k) % n]): k += 1
        if k > 1:
            jj = (start+i+1) % n; corner = 'c12' if {s[jj], s[(jj+1) % n]} == {1, 2} else 'c13'
        else: corner = '-'
        out.append((corner, k)); i += k
    return out
LONG = None
def cv(X, y, k=10):
    idx = np.random.default_rng(0).permutation(len(y)); err = np.zeros(len(y))
    for f in range(k):
        te = idx[f::k]; tr = np.setdiff1d(idx, te)
        c, *_ = np.linalg.lstsq(X[tr], y[tr], rcond=None); err[te] = (X[te] @ c - y[te]) / y[te]
    return '%.2f%% (long: %.2f%%)' % (np.sqrt(np.mean(err**2))*100, np.sqrt(np.mean(err[LONG]**2))*100)
for m3 in ['0.5', '0.75', '1', '2', '4', '5', '8', '10']:
    rs = [r for r in (eq if m3 == '1' else rows) if r['m3'] == m3]
    D = [digits(r['word']) for r in rs]; y = np.array([float(r['Tstar']) for r in rs])
    cnt = Counter(d for ds in D for d in ds)
    ns = np.array([len(word2syz(r['word'], 'P')) for r in rs], float); LONG = ns >= 40
    Lf = np.array([float(r['Lf']) for r in rs])[:, None]
    PR = np.array([[len(ds), sum(a-1 for c, a in ds)] for ds in D], float)
    print(f'm3={m3}: N={len(rs)}  digit census (corner, a): ' + ', '.join(f'{c}{a}:{v}' for (c, a), v in sorted(cnt.items(), key=lambda kv: (kv[0][0], kv[0][1]))[:14]))
    # model A: c(a) = alpha + beta (a-1) per corner type (3 params: alpha, beta12, beta13)
    XA = np.array([[sum(1 for c, a in ds), sum(a-1 for c, a in ds if c == 'c12'), sum(a-1 for c, a in ds if c == 'c13')] for ds in D], float)
    # model B: free cost per (corner, a) for a<=4, linear tail
    keys = sorted({(c, min(a, 5)) for ds in D for c, a in ds})
    XB = np.array([[sum(1 for c, a in ds if (c, min(a, 5)) == k) + 0*0 for k in keys] for ds in D], float)
    XB = np.c_[XB, [sum(max(a-5, 0) for c, a in ds) for ds in D]]
    XA = XA[:, XA.sum(0) > 0]; XB = XB[:, XB.sum(0) > 0]
    if len(y) > 30:
        cA, *_ = np.linalg.lstsq(XA, y, rcond=None); cB, *_ = np.linalg.lstsq(XB, y, rcond=None)
        print(f'   CV: Lf law {cv(Lf,y)} | n_s law {cv(ns[:,None],y)} | 2-param pass/turn {cv(PR,y)}   [long = n_s>=40: {LONG.sum()} orbits]')
        print(f'   pass/turn by corner (alpha, beta_c12?, beta_c13): {np.round(cA,4)}  CV {cv(XA,y)}   | free digit costs CV {cv(XB,y)}  ({XB.shape[1]} params)')
        print('   free costs: ' + ', '.join(f'{k[0]}{k[1]}:{v:.3f}' for k, v in zip(keys + [('tail', '>5')], cB)))
