# SKEPTIC T040: the |H|-th root law in the model, counted EXACTLY through Corollary S (Architect T031).
# A primitive admissible class c <-> (its PGL(2,Z)-root necklace alpha, an orientation/labelling); W = h_alpha^e,
# e = ord phi(h_alpha), n_s = e * sum(alpha); each primitive necklace alpha carries 12/e classes; |Stab| = e(1+r),
# r = [alpha reversal-symmetric].  Primitive necklaces of compositions of M <-> binary Lyndon words of length M.
# Also checks the parity identity  (-1)^{sum alpha} = chi(phi(h_alpha)) = sgn(h mod 2) * det h.
import sys, math, collections
MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 22
def lyndon(n):                      # Duval: all binary Lyndon words of length exactly n
    w = [-1]
    while w:
        w[-1] += 1
        if len(w) == n: yield ''.join(map(str, w))
        m = len(w)
        while len(w) < n: w.append(w[len(w) - m])
        while w and w[-1] == 1: w.pop()
# GL(2,F2) elements as 4-bit tuples; permutation sign via action on the 3 nonzero vectors
def mul(A, B):
    return ((A[0]*B[0] + A[1]*B[2]) % 2, (A[0]*B[1] + A[1]*B[3]) % 2, (A[2]*B[0] + A[3]*B[2]) % 2, (A[2]*B[1] + A[3]*B[3]) % 2)
I = (1, 0, 0, 1); ODD = (1, 1, 1, 0); EVEN = (0, 1, 1, 0)
VECS = [(1, 0), (0, 1), (1, 1)]
def act(A, v): return ((A[0]*v[0] + A[1]*v[1]) % 2, (A[2]*v[0] + A[3]*v[1]) % 2)
def sgn(A):
    p = [VECS.index(act(A, v)) for v in VECS]
    return 1 if sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3)) % 2 == 0 else -1
def ordA(A):
    k, X = 1, A
    while X != I: X = mul(X, A); k += 1
    return k
cnt = collections.defaultdict(collections.Counter)   # cnt[(e,r)][M] = number of primitive necklaces
parity_bad = 0; total = 0
for M in range(1, MMAX + 1):
    for w in (['1'] if M == 1 else lyndon(M)):
        if '1' not in w: continue
        i = w.index('1'); s = w[i:] + w[:i]                  # starts with a part
        parts = [len(p) + 1 for p in s[1:].split('1')] if s.count('1') > 1 else [M]
        if s.count('1') > 1:
            parts = []; cur = 0
            for ch in s[1:] + '1':
                cur += 1
                if ch == '1': parts.append(cur); cur = 0
        A = I
        for a in parts: A = mul(A, ODD if a % 2 else EVEN)
        k = len(parts); det = (-1) ** k
        e = math.lcm(ordA(A), 1 if det == 1 else 2)
        r = 1 if w[::-1] in w + w else 0
        cnt[(e, r)][M] += 1; total += 1
        if (-1) ** M != sgn(A) * det: parity_bad += 1
print(f"primitive necklaces with sum <= {MMAX}: {total};  parity identity (-1)^sum = sgn(h mod 2) det h  violations: {parity_bad}")
# classes: n_s = e*M, 12/e classes per necklace.  Cumulative class counts N_H(X), |H| = e(1+r).
print("\nper type (e = forward order, r = reversible, |H| = e(1+r)); X = n_s; local exponent = log2(N(X)/N(X-2|H|... )) ")
for (e, r) in sorted(cnt):
    H = e * (1 + r)
    xs = sorted(e * M for M in cnt[(e, r)])
    cum = 0; CUM = {}
    for M in range(1, MMAX + 1):
        cum += cnt[(e, r)][M] * 12 // e; CUM[e * M] = cum
    Ms = [M for M in range(1, MMAX + 1)]
    # local exponent in n_s: log2(CUM(eM)/CUM(e(M-4)))/(4e)   (step of 4 in M covers parity classes)
    loc = [(e*M, math.log2(CUM[e*M] / CUM[e*(M-4)]) / (4*e)) for M in Ms if M > 4 and CUM.get(e*(M-4), 0) > 0]
    print(f" e={e} r={r} |H|={H:2d}  1/|H|={1/H:.4f}  first n_s={min(xs)}  N(X) at X={e*MMAX}: {CUM[e*MMAX]}  "
          f"local exps (last 4): " + " ".join(f"X={x}:{v:.4f}" for x, v in loc[-4:]))
# prefactor test: N_H(X) * 2^{-X/|H|} * X^{1-r}  should stay bounded (non-rev: ~2^{X/H}/X ; rev: ~2^{X/H})
print("\nprefactor  N_H(X) 2^{-X/|H|} X^{1-r}  at the last 6 sizes (should level off):")
for (e, r) in sorted(cnt):
    H = e * (1 + r); cum = 0; vals = []
    for M in range(1, MMAX + 1):
        cum += cnt[(e, r)][M] * 12 // e
        X = e * M; vals.append((X, cum * 2 ** (-X / H) * X ** (1 - r)))
    print(f" e={e} r={r} |H|={H:2d}: " + "  ".join(f"{x}:{v:.3f}" for x, v in vals[-6:]))
