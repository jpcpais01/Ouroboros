# (1) identity |w| = n_s - m_3 (m_k = #syzygies with body k in the middle) for the Li-Liao words (convention P);
# (2) cross-validated comparison of period laws; (3) labelled 2-parameter law (m_1+m_2, m_3) vs S3-invariant (P, R).
import csv, numpy as np
from heretic_T0xx_syzygy import syz
rows = list(csv.DictReader(open('heretic_liao2017.csv')))
T = np.array([float(r['Tstar']) for r in rows]); L = np.array([len(r['word']) for r in rows], float)
seqs = [syz(r['word'], 'P') for r in rows]
m = np.array([[s.count(k) for k in (1, 2, 3)] for s in seqs], float); ns = m.sum(1)
print('identity |w| = n_s - m_3 holds for', int(np.sum(L == ns - m[:, 2])), 'of', len(rows))
P = np.array([sum(1 for i in range(len(s)) if s[i-1] != s[(i+1) % len(s)]) for s in seqs], float); R = ns - P
models = {'c*L_f': L[:, None], 'c*n_s': ns[:, None], 'a*(m1+m2)+b*m3 (labelled)': np.c_[m[:, 0] + m[:, 1], m[:, 2]],
          'a*P+b*R (S3-invariant)': np.c_[P, R], 'a*P+b*R+c*m3': np.c_[P, R, m[:, 2]]}
rng = np.random.default_rng(0); idx = rng.permutation(len(T)); A, B = idx[::2], idx[1::2]
for name, X in models.items():
    out = []
    for tr, te in ((A, B), (B, A)):
        c, *_ = np.linalg.lstsq(X[tr], T[tr], rcond=None); rel = (T[te] - X[te] @ c) / T[te]
        out.append((np.sqrt(np.mean(rel ** 2)), np.abs(rel).max(), c))
    print(f'{name:30s} held-out rms {out[0][0]:.4f}/{out[1][0]:.4f}  max {out[0][1]:.3f}/{out[1][1]:.3f}  coef {np.round(out[0][2],4)}')
# predicted ratio for pure windings: around c_12 ((aB)^k: all turns, m3=0) vs around c_13 (a^k: all turns, m3=k)
c, *_ = np.linalg.lstsq(np.c_[P, R], T, rcond=None)
print('fitted alpha=%.4f (pass), beta=%.4f (turn); Kepler floor per turn pi/4=%.4f' % (c[0], c[1], np.pi / 4))
print('extrapolated T*/L_f for (aB)^k: %.3f ; for a^k: %.3f ; figure-eight-like all-pass: %.3f' % (c[1], 2 * c[1], 1.5 * c[0]))
