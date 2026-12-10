# CRAFTSMAN T028 (a, more catalogues): E8 / realized-syzygy version on
#  (1) Hristov et al. 164 NONTRIVIAL choreographies (db2.fmi.uni-sofia.bg/3bodychor164: nontriv_180.txt, words_nontriv.txt);
#      n_s from the free-group word via Convention P (a=13, A=31, b=23, B=32), reduced cyclically.
#  (2) Hristov-Hristova-Dmitrasinovic-Tanikawa free-fall set (3bodyfree, arXiv 2308.16159): 236 self-dual solutions
#      with their half syzygy sequences from the site's table.  Free-fall orbits are brake orbits (trivial class), so
#      only the REALIZED count n_raw = 2 * half length makes sense.
# usage: python3 craftsman_T028_E8_more.py /tmp/ffall
import sys, re, numpy as np
from mpmath import mp, mpf
mp.dps = 40
D = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ffall'
T8 = mpf('9.2376812507245496961702104423909692174138850395881431264638892770908713')
R8 = T8/6
CONV = {'a': [1, 3], 'A': [3, 1], 'b': [2, 3], 'B': [3, 2]}
def reduce_cyclic(seq):
    st = []
    for s in seq:
        if st and st[-1] == s: st.pop()
        else: st.append(s)
    while len(st) >= 2 and st[0] == st[-1]: st = st[1:-1]
    return st
num = [l.split() for l in open(D + '/nontriv_180.txt') if l.strip()]
wd = [l.split() for l in open(D + '/words_nontriv.txt') if l.strip()]
rat = []
for (vx, vy, T, Ts), (w, L) in zip(num, wd):
    s = reduce_cyclic([x for c in w for x in CONV[c]]); n = len(s)
    rat.append((mpf(Ts)/n/R8 - 1, n, n % 6, float(mpf(Ts)), w[:24]))
rat.sort(key=lambda r: -r[0])
print(f"nontrivial choreographies: {len(rat)}; n_s mod 6 values: {sorted(set(r[2] for r in rat))}")
print(f"  T*/n_s relative to the eight: max {float(rat[0][0]):+.4e}, min {float(rat[-1][0]):+.4e}; #above eight: {sum(1 for r in rat if r[0] > 0)}")
for r in rat[:3]: print(f"    top: n_s={r[1]} T*={r[3]:.4f} rel={float(r[0]):+.4e} word={r[4]}")
print(f"    bottom: n_s={rat[-1][1]} T*={rat[-1][3]:.4f} rel={float(rat[-1][0]):+.4e}")
# self-dual free-fall
h = open(D + '/free.html').read()
rows = re.findall(r'<tr>(.*?)</tr>', h, re.S)[1:]
sd = [l.split() for l in open(D + '/sd_80.txt') if l.strip()]
out = []
for r, (x, y, T, Ts) in zip(rows, sd):
    cells = [re.sub(r'<[^>]*>', '', c).strip() for c in re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)]
    half = cells[3]; hl = int(cells[4]); assert len(half) == hl, (half, hl)
    out.append((float(mpf(Ts)), 2*hl, half))
q = np.array([o[0]/o[1] for o in out])
print(f"\nfree-fall self-dual: {len(out)} orbits; T*/n_raw (n_raw = 2 x half length): max {q.max():.5f} (eight {float(R8):.5f}), min {q.min():.5f}, median {np.median(q):.4f}")
i = int(np.argmax(q)); print(f"   max at T*={out[i][0]:.4f} n_raw={out[i][1]} half={out[i][2]}")
i = int(np.argmin(q)); print(f"   min at T*={out[i][0]:.4f} n_raw={out[i][1]} half={out[i][2]}")
# Tier I (B3) on the 164 nontrivial choreographies (words only): s_{i+n/3} = sigma(s_i) for a 3-cycle sigma,
# n = 0 mod 6, g = product of the first n/3 cutting letters has odd trace, tr W = t^3 - 3t.
Lm = np.array([[1, 0], [1, 1]], dtype=object); Rm = np.array([[1, 1], [0, 1]], dtype=object)
ok = 0; bad = []
for (w, L) in wd:
    s = reduce_cyclic([x for c in w for x in CONV[c]]); n = len(s); m = n//3
    eps = [((1 if (s[(i+1) % n]-s[i]) % 3 == 1 else -1) * (1 if i % 2 == 0 else -1)) for i in range(n)]
    sh = any(all((s[(i+m) % n]-s[i]) % 3 == c for i in range(n)) for c in (1, 2))
    M = np.identity(2, dtype=object); G = None
    for i, e in enumerate(eps):
        if i == m: G = M.copy()
        M = M.dot(Lm if e > 0 else Rm)
    t = abs(int(G[0, 0]+G[1, 1])); tW = abs(int(M[0, 0]+M[1, 1]))
    good = (n % 6 == 0) and sh and t % 2 == 1 and tW == t**3-3*t
    ok += good
    if not good: bad.append((w, n, sh, t, tW))
print(f"\nTier I (B3) on 164 nontrivial choreography words: {ok}/164 pass (n=0 mod 6, 3-cycle shift, tr g odd, tr W = t^3-3t)")
for b in bad[:5]: print("   FAIL", b)
