# T020 (ARCHITECT): check the hemisphere-parity claims behind the Lean theorems
# `antiholomorphic_half_period` / `holomorphic_half_period` on the Li-Liao 695 orbits:
# for each reduced cyclic syzygy sequence s (Heretic's convention P), list the half-period symmetries
# s_{i+n/2} = pi(s_i) (pi in S3) and record the parity of n/2.  Prediction (paper proof, T020):
#   class A: pi = id, n/2 odd  (mirror, hemisphere-swapping)      -> det h = -1
#   class B: pi = transposition, n/2 even (mirror o transposition) -> det h = -1
#   class C: no half-period symmetry with pi^2 = id of these types.
# Also: the reflection product W(s) is computed and the trace compared with the L/R cutting product.
import itertools, collections
CONV = {'a': [1, 3], 'A': [3, 1], 'b': [2, 3], 'B': [3, 2]}
def reduce_cyclic(seq):
    st = []
    for s in seq:
        if st and st[-1] == s: st.pop()
        else: st.append(s)
    while len(st) >= 2 and st[0] == st[-1]:
        st = st[1:-1]
    return st
rows = [l.split() for l in open('architect_Tidea_liao_orbits.txt') if not l.startswith('#')]
perms = list(itertools.permutations([1, 2, 3]))
def sign(p):
    inv = sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j]); return (-1) ** inv
stats = collections.Counter()
for r in rows:
    cls, word = r[0], r[7]
    s = reduce_cyclic([x for ch in word for x in CONV[ch]])
    n = len(s); assert n % 2 == 0
    m = n // 2
    found = []
    for p in perms:
        pi = {1: p[0], 2: p[1], 3: p[2]}
        if all(s[(i + m) % n] == pi[s[i]] for i in range(n)):
            kind = 'id' if p == (1, 2, 3) else ('transp' if sign(p) == -1 else '3cyc')
            found.append(kind)
    sub = cls.split('.')[1][0]  # A, B, C
    key = (sub, tuple(sorted(found)), 'n/2 odd' if m % 2 else 'n/2 even')
    stats[key] += 1
for k, v in sorted(stats.items()): print(k, v)
