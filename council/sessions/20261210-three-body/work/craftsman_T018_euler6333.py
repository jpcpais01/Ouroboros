# CRAFTSMAN T018: held-out test of the pass/turn (CF digit) law on Hristov-Hristova, Astron. Comput. 49 (2024),
# arXiv:2404.16526: 12,431 Euler-configuration i.c.s = 6,333 distinct equal-mass L=0 orbits, T* < ~70.
# Data from http://db2.fmi.uni-sofia.bg/3bodyeuler/ : 100_12431.txt (vx vy T T*), syz_12431.txt (syzygy string, count).
# The law's constants are FROZEN at the Li-Liao fit (T009: alpha=1.5675, beta=1.0911); no refit for the test.
# usage: python3 craftsman_T018_euler6333.py <dir with e_100_12431.txt, e_syz_12431.txt>
import sys, numpy as np, csv
from collections import Counter
D = sys.argv[1]; W = __file__.rsplit('/', 1)[0]
nums = [l.split() for l in open(D + '/e_100_12431.txt') if l.strip()]
syz = [l.split() for l in open(D + '/e_syz_12431.txt') if l.strip()]
def reduce_cyclic(seq):
    s = list(seq); changed = True
    while changed and len(s) > 1:
        changed = False
        for i in range(len(s)):
            j = (i+1) % len(s)
            if s[i] == s[j]: s = [x for k, x in enumerate(s) if k not in (i, j)]; changed = True; break
    return s
rows = []; nstut = 0; badlen = 0
for (vx, vy, T, Ts), (st, cnt) in zip(nums, syz):
    raw = list(st)
    if raw[0] == raw[-1] and len(raw) - 1 == int(cnt): raw = raw[:-1]
    else: badlen += 1
    s = reduce_cyclic(raw); nstut += (len(s) != len(raw))
    n = len(s)
    R = sum(s[(i-1) % n] == s[(i+1) % n] for i in range(n)); P = n - R
    runs = []   # turn-run lengths -> digits
    rows.append(dict(vx=float(vx), vy=float(vy), T=float(T), Ts=float(Ts), n=n, P=P, R=R, s=''.join(s)))
print(f'i.c.s {len(rows)}; syzygy strings not of form (cyclic, closing letter repeated): {badlen}; with stutters: {nstut}')
# distinct solutions: identical T* to 1e-10 relative
seen = {}; uniq = []
for r in rows:
    k = round(r['Ts'], 8)
    if k not in seen: seen[k] = r; uniq.append(r)
print(f'distinct T*: {len(uniq)}')
y = np.array([r['Ts'] for r in uniq]); P = np.array([r['P'] for r in uniq], float); R = np.array([r['R'] for r in uniq], float); n = P + R
ok = P > 0
print(f'orbits with P=0 (peripheral, excluded): {(~ok).sum()};  n_s range {int(n.min())}..{int(n.max())}; turn fraction mean {np.mean(R[ok]/n[ok]):.3f}')
a0, b0 = 1.5675, 1.0911
pred = a0*P + b0*R; rel = (pred - y)/y
def stats(m, lab):
    e = rel[m]; print(f'  {lab:38s} N={m.sum():5d}  rel rms {np.sqrt(np.mean(e**2))*100:5.2f}%  median|err| {np.median(abs(e))*100:5.2f}%  mean err {e.mean()*100:+5.2f}%  >5%: {np.mean(abs(e)>0.05)*100:4.1f}%')
print('FROZEN Li-Liao law T* = 1.5675 P + 1.0911 R  (held out):')
stats(ok, 'all')
for lo, hi in [(0, 20), (20, 30), (30, 40), (40, 60), (60, 200)]:
    stats(ok & (n >= lo) & (n < hi), f'n_s in [{lo},{hi})')
c, *_ = np.linalg.lstsq(np.c_[P, R][ok], y[ok], rcond=None)
e2 = (np.c_[P, R][ok] @ c - y[ok])/y[ok]
cn = np.sum(n[ok]*y[ok])/np.sum(n[ok]**2); en = (cn*n[ok]-y[ok])/y[ok]
print(f'refit on this set: alpha={c[0]:.4f} beta={c[1]:.4f}, rel rms {np.sqrt(np.mean(e2**2))*100:.2f}%   | one-constant c*n_s: c={cn:.4f}, rel rms {np.sqrt(np.mean(en**2))*100:.2f}%')
# digit census (turn-run lengths)
dc = Counter()
for r in uniq:
    s = r['s']; m = len(s); turn = [s[(i-1) % m] == s[(i+1) % m] for i in range(m)]
    if all(turn): continue
    st = next(i for i in range(m) if not turn[i]); k = 0
    for i in range(1, m+1):
        if turn[(st+i) % m]: k += 1
        else: dc[k+1] += 1; k = 0
print('digit census a -> count:', sorted(dc.items()))
with open(W + '/data/euler6333_PR.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['Tstar', 'n_s', 'P', 'R', 'syz'])
    for r in uniq: w.writerow([r['Ts'], r['n'], r['P'], r['R'], r['s']])
