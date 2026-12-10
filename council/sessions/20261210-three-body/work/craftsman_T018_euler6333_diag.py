# CRAFTSMAN T018: where does the frozen pass/turn law fail on the 6,333-orbit Euler set? Error vs stutters,
# maximal digit (longest turn run + 1), and the energy (closeness to E=0: |E| small = wide/hierarchical orbits).
import sys, numpy as np
D = sys.argv[1]
nums = [l.split() for l in open(D + '/e_100_12431.txt') if l.strip()]
syz = [l.split() for l in open(D + '/e_syz_12431.txt') if l.strip()]
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from craftsman_T018_euler6333 import reduce_cyclic
seen = set(); R_ = []
for (vx, vy, T, Ts), (st, cnt) in zip(nums, syz):
    k = round(float(Ts), 8)
    if k in seen: continue
    seen.add(k); raw = list(st)[:-1]; s = reduce_cyclic(raw); n = len(s)
    if n == 0: continue
    turn = [s[(i-1) % n] == s[(i+1) % n] for i in range(n)]
    if all(turn): continue
    st0 = next(i for i in range(n) if not turn[i]); digs = []; kk = 0
    for i in range(1, n+1):
        if turn[(st0+i) % n]: kk += 1
        else: digs.append(kk+1); kk = 0
    P = n - sum(turn); R = sum(turn); E = -2.5 + 3*(float(vx)**2 + float(vy)**2)
    R_.append((float(Ts), n, P, R, max(digs), len(raw) - n, E, digs))
a = np.array([r[:7] for r in R_]); Ts, n, P, R, amax, nst, E = a.T
rel = (1.5675*P + 1.0911*R - Ts)/Ts
def show(m, lab):
    e = rel[m]; print(f'  {lab:34s} N={m.sum():5d}  rel rms {np.sqrt(np.mean(e**2))*100:6.2f}%  median {np.median(e)*100:+6.2f}%')
print('frozen law error split by maximal digit a_max (= longest turn run + 1):')
for lo, hi in [(1, 2), (2, 3), (3, 4), (4, 6), (6, 10), (10, 40)]: show((amax >= lo) & (amax < hi), f'a_max in [{lo},{hi})')
print('split by stutter syzygies (raw - reduced length):')
show(nst == 0, 'no stutters'); show(nst > 0, 'with stutters')
print('split by energy E (i.c. scale: r12(0)=2):')
for lo, hi in [(-2.5, -1.5), (-1.5, -1.0), (-1.0, -0.6), (-0.6, -0.3), (-0.3, 0)]: show((E >= lo) & (E < hi), f'E in [{lo},{hi})')
m = (amax <= 2) & (nst == 0); show(m, 'a_max<=2 and no stutters')
c, *_ = np.linalg.lstsq(np.c_[P, R][m], Ts[m], rcond=None); e = (np.c_[P, R][m]@c - Ts[m])/Ts[m]
print(f'  refit on a_max<=2, no stutters: alpha={c[0]:.4f} beta={c[1]:.4f} rel rms {np.sqrt(np.mean(e**2))*100:.2f}%')
# free digit costs (a capped at 12) on stutter-free orbits
from collections import Counter
m2 = nst == 0
keys = list(range(1, 13))
X = np.array([[sum(1 for d in r[7] if min(d, 12) == k) for k in keys] + [sum(max(d-12, 0) for d in r[7])] for r in R_], float)[m2]
keep = X.sum(0) > 0
c, *_ = np.linalg.lstsq(X[:, keep], Ts[m2], rcond=None); e = (X[:, keep]@c - Ts[m2])/Ts[m2]
print(f'free per-digit costs c(a) on stutter-free orbits (N={m2.sum()}), rel rms {np.sqrt(np.mean(e**2))*100:.2f}%:')
print('   ' + '  '.join(f'c({k})={v:.3f}' for k, v in zip([k for k, kp in zip(keys+['tail'], keep) if kp], c)))
cc = dict(zip([k for k, kp in zip(keys+['tail'], keep) if kp], c))
print('   increments c(a+1)-c(a): ' + '  '.join(f'{cc[k+1]-cc[k]:.3f}' for k in range(1, 12) if k in cc and k+1 in cc) + f'   (Kepler floor per turn pi/4 = {np.pi/4:.3f})')
