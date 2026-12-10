# Which topological length governs the scale-invariant period T* = T|E|^{3/2}?  Li-Liao 2017, 695 families.
import csv, numpy as np
from heretic_T0xx_syzygy import syz
rows = list(csv.DictReader(open('heretic_liao2017.csv')))
T = np.array([float(r['Tstar']) for r in rows]); L = np.array([len(r['word']) for r in rows], float)
cls = [r['cls'] for r in rows]
S = []; N = []
for r in rows:
    s = syz(r['word'], 'P'); S.append(len(s))
    n = {12: 0, 13: 0, 23: 0}
    for i in range(len(s)):
        p = tuple(sorted((s[i], s[(i + 1) % len(s)]))); n[10 * p[0] + p[1]] += 1
    N.append([n[12], n[13], n[23]])
S = np.array(S, float); N = np.array(N, float)
def report(name, X):
    X = np.atleast_2d(X.T).T
    c, *_ = np.linalg.lstsq(X, T, rcond=None); pred = X @ c; rel = (T - pred) / T
    print(f'{name:28s} coef={np.round(c,4)}  rel.err rms={np.sqrt(np.mean(rel**2)):.4f} max={np.max(np.abs(rel)):.4f}')
    return c
print('N =', len(rows))
report('T* ~ c L_f', L)
report('T* ~ c n_s', S)
report('T* ~ c L_f + d', np.c_[L, np.ones_like(L)])
report('T* ~ c n_s + d', np.c_[S, np.ones_like(S)])
report('T* ~ c12 n12+c13 n13+c23 n23', N)
report('T* ~ ... + d', np.c_[N, np.ones_like(S)])
print('ratio T*/L_f : mean %.4f sd %.4f  min %.4f max %.4f' % ((T/L).mean(), (T/L).std(), (T/L).min(), (T/L).max()))
print('ratio T*/n_s : mean %.4f sd %.4f  min %.4f max %.4f' % ((T/S).mean(), (T/S).std(), (T/S).min(), (T/S).max()))
print('CV (sd/mean): L_f %.4f   n_s %.4f' % ((T/L).std()/(T/L).mean(), (T/S).std()/(T/S).mean()))
print('n_s/L_f range', (S/L).min(), (S/L).max())
print('n12/n_s range', (N[:,0]/S).min(), (N[:,0]/S).max(), ' n13 vs n23 equal in', np.mean(N[:,1]==N[:,2]))
for c in sorted(set(cls)):
    m = np.array([x == c for x in cls])
    print(c, m.sum(), 'T*/L %.3f±%.3f' % ((T/L)[m].mean(), (T/L)[m].std()), ' T*/n_s %.4f±%.4f' % ((T/S)[m].mean(), (T/S)[m].std()))
np.save('heretic_T0xx_law.npy', np.c_[T, L, S, N])
