# VISIONARY T031 (c): the "Markov gap". Which CF necklaces with small n_s are realized by Newtonian orbits
# (Euler set, stutter-free; Li-Liao 2017 reduced words), and are any non-golden Markov-spectrum necklaces among them?
import sys, csv, itertools
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from visionary_T031_markov import digits, lagrange   # noqa (runs that script's report once)
W = __file__.rsplit('/', 1)[0]
def canon(a):
    m = len(a); rots = [tuple(a[i:]+a[:i]) for i in range(m)]
    rots += [tuple(r[::-1]) for r in rots]          # necklace up to rotation and reversal (S3 x O(2) blurs orientation)
    return min(rots)
D = '/tmp/sofia'
nums = [l.split() for l in open(D + '/e_100_12431.txt') if l.strip()]
syz = [l.split() for l in open(D + '/e_syz_12431.txt') if l.strip()]
real = {}
for (vx, vy, T, Ts), (st, cnt) in zip(nums, syz):
    raw = list(st)
    if not (raw[0] == raw[-1] and len(raw)-1 == int(cnt)): continue
    raw = [int(x) for x in raw[:-1]]
    if any(raw[i] == raw[(i+1) % len(raw)] for i in range(len(raw))): continue
    real.setdefault(canon(digits(raw)), []).append(('E', float(Ts)))
CONV = {'a': [1, 3], 'A': [3, 1], 'b': [2, 3], 'B': [3, 2]}
def reduce_cyclic(seq):
    st = []
    for s in seq:
        if st and st[-1] == s: st.pop()
        else: st.append(s)
    while len(st) >= 2 and st[0] == st[-1]: st = st[1:-1]
    return st
for r in csv.DictReader(open(f"{W}/data/liao2017_equal_mass.csv")):
    s = reduce_cyclic([x for c in r['word'] for x in CONV[c]])
    if len(s) < 2 or len(s) % 2: continue
    try: real.setdefault(canon(digits(s)), []).append(('L', float(r['Tstar'])))
    except StopIteration: pass
# all necklaces (even length, positive digits) with n_s <= NMAX
NMAX = 16
def comps(n):
    for k in range(2, n+1, 2):
        for c in itertools.combinations(range(1, n), k-1):
            parts = [b-a for a, b in zip((0,)+c, c+(n,))]
            yield parts
allneck = {}
for n in range(2, NMAX+1, 2) if False else range(2, NMAX+1):
    for p in comps(n):
        allneck[canon(p)] = n
print(f"\nnecklaces with n_s <= {NMAX}: {len(allneck)}; realized (Euler stutter-free or Li-Liao): {sum(1 for k in allneck if k in real)}")
print(" n_s  #all  #realized   Markov(<3) necklaces: realized?")
for n in range(2, NMAX+1):
    ks = [k for k, v in allneck.items() if v == n]
    if not ks: continue
    mk = [k for k in ks if lagrange(list(k)) < 3 - 1e-9]
    print(f" {n:3d} {len(ks):5d} {sum(k in real for k in ks):7d}    " + ", ".join(f"{''.join(map(str,k))}[{lagrange(list(k)):.3f}]:{'YES' if k in real else 'no'}" for k in mk))
