# VISIONARY T031 (b): root traces t = tr g (W = g^3) of the 164 Hristov et al. NONTRIVIAL choreographies
# (db2.fmi.uni-sofia.bg/3bodychor164, words via Craftsman's Convention P), plus the 462 trivial ones and the
# Suvakov-Shibayama/Li-Liao choreographies already in data/. Question: which root classes occur, how deep do they
# go into the cusp (Lagrange value of g's necklace), and does any lie on the Markov spectrum (< 3)?
import sys, json, math
from fractions import Fraction
D = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ffall'
W = __file__.rsplit('/', 1)[0]
CONV = {'a': [1, 3], 'A': [3, 1], 'b': [2, 3], 'B': [3, 2]}
def reduce_cyclic(seq):
    st = []
    for s in seq:
        if st and st[-1] == s: st.pop()
        else: st.append(s)
    while len(st) >= 2 and st[0] == st[-1]: st = st[1:-1]
    return st
R = {0: ((-1, 0), (0, 1)), 1: ((-1, 2), (0, 1)), 2: ((1, 0), (2, -1))}
def mm(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def Wmat(s):
    M = ((1, 0), (0, 1))
    for x in s: M = mm(M, R[x % 3])
    return M
def digits(s):
    n = len(s); eps = [((-1)**i) * (1 if (s[(i+1) % n]-s[i]) % 3 == 1 else -1) for i in range(n)]
    k = next(i for i in range(n) if eps[i] != eps[i-1]); e = eps[k:]+eps[:k]; out, c = [], 1
    for i in range(1, n):
        if e[i] == e[i-1]: c += 1
        else: out.append(c); c = 1
    out.append(c); return out
def cfval(seq):
    x = 0.0
    for a in reversed(seq): x = 1.0/(a + x)
    return x
def lagrange(a):
    m = len(a); return max(a[i] + cfval([a[(i+1+j) % m] for j in range(80)]) + cfval([a[(i-1-j) % m] for j in range(80)]) for i in range(m))
def primitive(a):
    m = len(a)
    for p in range(1, m+1):
        if m % p == 0 and a == a[p:]+a[:p]: return a[:p]
num = [l.split() for l in open(D + '/nontriv_180.txt') if l.strip()]
wd = [l.split() for l in open(D + '/words_nontriv.txt') if l.strip()]
markov = [1, 2, 5, 13, 29, 34, 89, 169, 194, 233, 433, 610, 985, 1325, 1597, 2897, 4181, 5741, 6466, 7561]
rows = []
for (vx, vy, T, Ts), (w, L) in zip(num, wd):
    s = reduce_cyclic([x for c in w for x in CONV[c]]); n = len(s)
    trW = abs(Wmat(s)[0][0] + Wmat(s)[1][1])
    t = round(trW ** (1/3)); 
    while t**3 - 3*t < trW: t += 1
    while t**3 - 3*t > trW: t -= 1
    assert t**3 - 3*t == trW
    u = s[:n//3]   # root word: digits of the root = digits of s over one third
    a = digits(s); ap = primitive(a)
    rows.append((n, t, lagrange(a), max(a), float(Ts)/n, ap if len(ap) <= 12 else ap[:12] + ['...'], len(ap)))
rows.sort(key=lambda r: r[2])
print(f"164 nontrivial choreographies: root trace t odd in {sum(r[1] % 2 for r in rows)}/{len(rows)}")
print(f"root traces of the form 3m, m Markov: {[r[1] for r in rows if r[1] % 3 == 0 and r[1]//3 in markov]}")
print(f"Lagrange value of the necklace: min {rows[0][2]:.5f}, max {rows[-1][2]:.3f};  #on Markov spectrum (<3): {sum(r[2] < 3 for r in rows)}")
print("lowest 10 (least hierarchical):  n_s  t=tr g   Lagrange  max digit  T*/n_s   primitive necklace")
for r in rows[:10]: print(f"  {r[0]:5d} {r[1]:>14d} {r[2]:.5f} {r[3]:3d} {r[4]:.5f}  {r[5]} (period {r[6]})")
import numpy as np
from scipy.stats import spearmanr
print(f"Spearman(T*/n_s, Lagrange) over the 164: {spearmanr([r[4] for r in rows], [r[2] for r in rows]).correlation:+.3f}")
