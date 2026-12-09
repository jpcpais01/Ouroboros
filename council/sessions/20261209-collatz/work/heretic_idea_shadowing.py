"""HERETIC, opening idea round, session 20261209-collatz.
Accelerated Collatz T(n) = n/2 (n even), (3n+1)/2 (n odd), extended to Z_2 / Z_(2).
Checks:
 (1) Shadowing lemma: if parity seq of N agrees with W^infty for L steps and
     2^L > |D_W| * |N - r_W|  (D_W = 2^k-3^m, r_W = c_W/D_W), then N = r_W.
     Exhaustive test: N in [1, NMAX], all words W of length <= KMAX.
 (2) Sanity / barrier: integer cycle points r_W found for |W|<=KMAX
     (should recover 1,2 for 3x+1 and -1,-5,-7,-17,... for negatives = 3x-1).
"""
from fractions import Fraction
from itertools import product

def T(n):  # works for ints (incl. negative) and Fractions with odd denominator
    if isinstance(n, Fraction):
        par = (n.numerator % 2)  # denominator odd
    else:
        par = n % 2
    return ((3*n+1)/2 if isinstance(n, Fraction) else (3*n+1)//2) if par else (n/2 if isinstance(n, Fraction) else n//2), par

def parity_seq(n, L):
    out = []
    for _ in range(L):
        n, p = T(n)
        out.append(p)
    return out

def cW(W):
    k, m = len(W), sum(W)
    ones = [i for i, b in enumerate(W) if b]
    return sum(3**(m-1-i) * 2**ki for i, ki in enumerate(ones))

def rW(W):
    k, m = len(W), sum(W)
    D = 2**k - 3**m
    return Fraction(cW(W), D), D

# (1) exhaustive shadowing check
NMAX, KMAX, LMAX = 3000, 10, 60
viol, tight = 0, []
words = [W for k in range(1, KMAX+1) for W in product((0, 1), repeat=k)]
# keep primitive words only
def primitive(W):
    k = len(W)
    return all(W != W[d:]+W[:d] for d in range(1, k) if k % d == 0)
words = [W for W in words if primitive(W)]
seqs = {N: parity_seq(N, LMAX) for N in range(1, NMAX+1)}
for W in words:
    r, D = rW(W)
    k = len(W)
    per = list(W) * (LMAX//k + 2)
    for N in range(1, NMAX+1):
        s = seqs[N]
        L = 0
        while L < LMAX and s[L] == per[L]:
            L += 1
        if L == LMAX or N == r:
            continue
        bound = abs(N*D - cW(W))             # = |D||N-r|; lemma: 2^L | N*D - c, so 2^L <= bound
        if 2**L > bound:
            viol += 1
        tight.append((L - bound.bit_length(), N, W, L))
print("(1) shadowing lemma: words tested", len(words), "N<=", NMAX, "violations:", viol)
tight.sort(reverse=True)
print("    tightest cases (L - log2 bound, N, W, L):", tight[:3])

# (2) integer cycle points among rational cycles, |W| <= 24
found = set()
for k in range(1, 25):
    for m in range(0, k+1):
        D = 2**k - 3**m
        if D == 0: continue
for k in range(1, 19):
    for W in product((0, 1), repeat=k):
        if not primitive(W): continue
        r, D = rW(W)
        if r.denominator == 1:
            found.add(int(r))
print("(2) integer periodic points with primitive period <= 18:", sorted(found))
