# VISIONARY T031: is T*/n_s governed by the Lagrange (Markov) value of the CF necklace?
# Lagrange value of a periodic necklace a: max_i a_i + [0;a_{i+1},...] + [0;a_{i-1},...]  (sqrt5 for the eight,
# < 3 exactly for Markov classes, digits in {1,2} with Christoffel structure). Physical reading: how deep the
# orbit's modular geodesic goes into the cusp = how close to a hierarchical binary (collision) it ever gets.
import csv, numpy as np, sys
from scipy.stats import spearmanr
W = __file__.rsplit('/', 1)[0]
R8 = 9.2376812507245496961702104423909/6
def digits(s):
    s = [int(x) for x in s]; n = len(s)
    if n % 2: return None
    eps = [((-1)**i) * (1 if (s[(i+1) % n]-s[i]) % 3 == 1 else -1) for i in range(n)]
    if all(e == eps[0] for e in eps): return None
    k = next(i for i in range(n) if eps[i] != eps[i-1]); e = eps[k:]+eps[:k]
    out, c = [], 1
    for i in range(1, n):
        if e[i] == e[i-1]: c += 1
        else: out.append(c); c = 1
    out.append(c); return out
def cfval(seq, depth=60):
    x = 0.0
    for a in reversed(seq[:depth]): x = 1.0/(a + x)
    return x
def lagrange(a):
    m = len(a); A = a*(60//m+2); best = 0
    for i in range(m):
        fwd = [A[(i+1+j) % m] for j in range(60)]; bwd = [A[(i-1-j) % m] for j in range(60)]
        best = max(best, a[i] + cfval(fwd) + cfval(bwd))
    return best
# raw syzygy strings of Hristov-Hristova (db2.fmi.uni-sofia.bg/3bodyeuler), as in craftsman_T028_E8.py;
# keep STUTTER-FREE orbits only (raw = reduced), distinct T*
D = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sofia'
nums = [l.split() for l in open(D + '/e_100_12431.txt') if l.strip()]
syz = [l.split() for l in open(D + '/e_syz_12431.txt') if l.strip()]
rows = []; seen = set()
for (vx, vy, T, Ts), (st, cnt) in zip(nums, syz):
    raw = list(st)
    if not (raw[0] == raw[-1] and len(raw)-1 == int(cnt)): continue
    raw = raw[:-1]; key = round(float(Ts), 7)
    if key in seen: continue
    seen.add(key)
    if any(raw[i] == raw[(i+1) % len(raw)] for i in range(len(raw))): continue   # stutter
    d = digits(raw)
    if d is None: continue
    rows.append((float(Ts)/len(raw), lagrange(d), max(d), d, ''.join(raw), float(Ts)))
q = np.array([x[0] for x in rows]); L = np.array([x[1] for x in rows]); amax = np.array([x[2] for x in rows])
print(f"Euler stutter-free orbits with necklace: {len(rows)}")
print(f"Spearman(T*/n_s, Lagrange value) = {spearmanr(q, L).correlation:+.3f};  (T*/n_s, max digit) = {spearmanr(q, amax).correlation:+.3f}")
o = np.argsort(-q)
print("top 15 by T*/n_s:  ratio   rel-to-eight   Lagrange   necklace")
seen = 0
for i in o[:15]:
    print(f"  {q[i]:.6f}  {q[i]/R8-1:+.2e}  {L[i]:.5f}  {rows[i][3][:24]}")
mk = L < 3 - 1e-9
print(f"Markov-spectrum classes (Lagrange < 3): {mk.sum()};  their T*/n_s range {q[mk].min():.4f}..{q[mk].max():.4f}")
print(f"non-Markov classes: T*/n_s max {q[~mk].max():.6f} ({q[~mk].max()/R8-1:+.2e} rel)")
# binned
for lo, hi in ((2.2, 2.3), (2.3, 3.0), (3.0, 3.5), (3.5, 4.5), (4.5, 6.5), (6.5, 10.5), (10.5, 100)):
    s = (L >= lo) & (L < hi)
    if s.sum(): print(f"  Lagrange in [{lo},{hi}): N={s.sum():5d}  T*/n_s median {np.median(q[s]):.4f}  max {q[s].max():.4f}")
