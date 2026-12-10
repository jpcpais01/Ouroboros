# HERETIC T019: common loaders for the three catalogues, reduced syzygy sequences, digits (turn runs), stutters.
import csv, numpy as np, os
W = os.path.dirname(os.path.abspath(__file__))
SOFIA = '/tmp/sofia'   # e_100_12431.txt, e_syz_12431.txt from db2.fmi.uni-sofia.bg/3bodyeuler (Hristov-Hristova 2024)
CONV = {'a': [1, 3], 'A': [3, 1], 'b': [2, 3], 'B': [3, 2]}   # Heretic convention P (T008)
def reduce_cyclic(seq):
    st = []
    for s in seq:
        if st and st[-1] == s: st.pop()
        else: st.append(s)
    while len(st) >= 2 and st[0] == st[-1]: st = st[1:-1]
    return st
def canon(s):
    """canonical form of a cyclic sequence over {1,2,3} up to S3 relabelling, rotation, reversal"""
    import itertools
    n = len(s); best = None
    for p in itertools.permutations((1, 2, 3)):
        t = [p[x-1] for x in s]
        for u in (t, t[::-1]):
            for r in range(n):
                c = tuple(u[r:] + u[:r])
                if best is None or c < best: best = c
    return best
def digits(s):
    """turn-run digits: list of (a, pair) with a = 1 + length of the maximal turn run following a pass;
    pair = frozenset of the two alternating middle bodies of the run (the binary), None if a == 1"""
    n = len(s); turn = [s[(i-1) % n] == s[(i+1) % n] for i in range(n)]
    if all(turn) or n == 0: return None
    st = next(i for i in range(n) if not turn[i]); out = []; k = 0; pair = None
    for i in range(1, n+1):
        j = (st+i) % n
        if turn[j]:
            k += 1; pair = frozenset((s[j], s[(j+1) % n]))
        else:
            out.append((k+1, pair if k else None)); k = 0; pair = None
    return out
def load_euler():
    nums = [l.split() for l in open(SOFIA + '/e_100_12431.txt') if l.strip()]
    syz = [l.split() for l in open(SOFIA + '/e_syz_12431.txt') if l.strip()]
    seen = set(); out = []
    for (vx, vy, T, Ts), (st, cnt) in zip(nums, syz):
        k = round(float(Ts), 8)
        if k in seen: continue
        seen.add(k); raw = [int(c) for c in st]
        if raw[0] == raw[-1]: raw = raw[:-1]
        s = reduce_cyclic(raw)
        out.append(dict(vx=float(vx), vy=float(vy), T=float(T), Ts=float(Ts), raw=raw, s=s, nst=len(raw)-len(s)))
    return out
def load_liao():
    rows = list(csv.DictReader(open(W + '/data/liao2017_equal_mass.csv')))
    out = []
    for r in rows:
        s = reduce_cyclic([x for ch in r['word'] for x in CONV[ch]])
        out.append(dict(cls=r['cls'], n=r['n'], v1=float(r['v1']), v2=float(r['v2']), T=float(r['T']), Ts=float(r['Tstar']), s=s, word=r['word']))
    return out
def load_unequal():
    rows = list(csv.DictReader(open(W + '/data/liao2018_unequal_mass.csv')))
    out = []
    for r in rows:
        w = r['word']
        ok = all(not (w[i].lower() == w[i+1].lower() and w[i] != w[i+1]) for i in range(len(w)-1))
        if not ok: continue
        s = reduce_cyclic([x for ch in w for x in CONV[ch]])
        out.append(dict(cls=r['cls'], n=r['n'], m3=float(r['m3']), v1=float(r['v1']), v2=float(r['v2']), T=float(r['T']), Ts=float(r['Tstar']), s=s, word=w))
    return out
def PR(s):
    n = len(s); R = sum(s[(i-1) % n] == s[(i+1) % n] for i in range(n)); return n-R, R
