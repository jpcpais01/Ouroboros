# CRAFTSMAN T028 (b-ii): Architect T020 (C): an orbit with a reversing symmetry X(c-t) = g X(t), g=(rho,pi), has
#   s^rev = pi(s) up to rotation, and a reversal-symmetric CF necklace.  Every orbit of the Hristov-Hristova Euler
#   set (Euler configuration, v1=v2, L=0) is reversible (reversor (12) o point reflection, fixed set = the ansatz).
# Test on all distinct orbits of the 12,431-row file (raw syzygy strings, /tmp/sofia/e_syz_12431.txt):
#   (1) realized raw sequence: raw^rev = pi(raw) up to rotation, for some involution pi in S3 (which?);
#   (2) reduced sequence s: same;   (3) necklace (runs of the cutting word): a^rev = a up to rotation.
# usage: python3 craftsman_T028_euler_reversal.py [/tmp/sofia]
import sys, collections
D = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sofia'
nums = [l.split() for l in open(D + '/e_100_12431.txt') if l.strip()]
syz = [l.split() for l in open(D + '/e_syz_12431.txt') if l.strip()]
def reduce_cyclic(seq):
    st = []
    for s in seq:
        if st and st[-1] == s: st.pop()
        else: st.append(s)
    while len(st) >= 2 and st[0] == st[-1]: st = st[1:-1]
    return st
def rot_eq(a, b):
    if len(a) != len(b): return False
    if not a: return True
    bb = b + b; n = len(a)
    return any(bb[i:i+n] == a for i in range(n))
INV = {'id': {1: 1, 2: 2, 3: 3}, '(12)': {1: 2, 2: 1, 3: 3}, '(13)': {1: 3, 3: 1, 2: 2}, '(23)': {2: 3, 3: 2, 1: 1}}
def rev_syms(s): return [k for k, p in INV.items() if rot_eq([p[x] for x in s[::-1]], s)]
def necklace(s):
    n = len(s)
    if n == 0: return None
    eps = [((1 if (s[(i+1) % n]-s[i]) % 3 == 1 else -1) * (1 if i % 2 == 0 else -1)) for i in range(n)]
    if all(e == eps[0] for e in eps): return None
    k = next(i for i in range(n) if eps[i] != eps[i-1]); e = eps[k:] + eps[:k]; runs = []; c = 1
    for i in range(1, n):
        if e[i] == e[i-1]: c += 1
        else: runs.append(c); c = 1
    runs.append(c); return runs
seen = set(); st = collections.Counter(); fails = []
for (vx, vy, T, Ts), (raw, cnt) in zip(nums, syz):
    key = round(float(Ts), 7)
    if key in seen: continue
    seen.add(key)
    r = [int(c) for c in raw[:-1]]; s = reduce_cyclic(r)
    rs = rev_syms(r); ss = rev_syms(s); a = necklace(s)
    st['orbits'] += 1
    st['raw reversible via ' + ('/'.join(rs) if rs else 'NONE')] += 1
    if not s: st['reduced empty (trivial class)'] += 1; continue
    st['reduced reversible via ' + ('/'.join(ss) if ss else 'NONE')] += 1
    if a is None: st['peripheral (P=0)'] += 1; continue
    ok = rot_eq(a[::-1], a); st['necklace reversal-symmetric' if ok else 'necklace NOT reversal-symmetric'] += 1
    if a == list(reversed(a)) or ok: pass
    if not ok or not ss or not rs: fails.append((Ts[:12], raw[:50], a))
    # finer: is the necklace a palindrome about TWO points (reciprocal-type) -- record digit-sum parity of the axis
for k in sorted(st): print(f"{k:45s} {st[k]}")
print("failures:", len(fails))
for f in fails[:10]: print("  ", f)
