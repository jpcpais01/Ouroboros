# HERETIC T017: how tight is the chain-rule (Luria/Simkin-type) entropy bound for the number Z(n) of
# 2n-configurations?  For the uniform solution S and a uniform random order of the rows,
#   ln Z = H(S) <= E_S E_order sum_i ln C(U_i, 2),
# U_i = number of cells of row i not on a line through two points of earlier rows (full columns included).
# Baseline: the same bound for 2-regular matrices, U_i^col = number of non-full columns, against ln M(n).
import numpy as np, math, random, sys, os
from math import comb, log, gcd
here = os.path.dirname(os.path.abspath(__file__))
random.seed(1)

def M(n):  # number of 2-regular n x n 0/1 matrices (A001499) by DP on (#cols with 0, #cols with 1)
    st = {(n, 0): 1}
    for _ in range(n):
        new = {}
        for (a, b), w in st.items():
            for k0 in range(3):  # columns taken from the 0-class
                k1 = 2 - k0
                if k0 > a or k1 > b: continue
                ways = comb(a, k0) * comb(b, k1)
                key = (a - k0, b + k0 - k1)
                new[key] = new.get(key, 0) + w * ways
        st = new
    return st.get((0, 0), 0)

def linemask(n, p, q):
    (x1, y1), (x2, y2) = p, q
    dx, dy = x2 - x1, y2 - y1
    g = gcd(abs(dx), abs(dy)); sx, sy = dx // g, dy // g
    m = 0
    x, y = x1, y1
    while 0 <= x < n and 0 <= y < n: m |= 1 << (y * n + x); x -= sx; y -= sy
    x, y = x1 + sx, y1 + sy
    while 0 <= x < n and 0 <= y < n: m |= 1 << (y * n + x); x += sx; y += sy
    return m

def F(n, pts, orders):
    rows = {}
    for (x, y) in pts: rows.setdefault(y, []).append((x, y))
    rowmask = {y: sum(1 << (y * n + x) for x in range(n)) for y in range(n)}
    pair = {}
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            pair[(pts[i], pts[j])] = pair[(pts[j], pts[i])] = linemask(n, pts[i], pts[j])
    tot = totc = 0.0
    for _ in range(orders):
        order = list(range(n)); random.shuffle(order)
        blocked = 0; done = []; colcnt = [0] * n
        for y in order:
            U = bin(rowmask[y] & ~blocked).count("1")
            Uc = sum(1 for c in colcnt if c < 2)
            tot += log(comb(U, 2)); totc += log(comb(Uc, 2))
            for p in rows[y]:
                for q in done: blocked |= pair[(p, q)]
                colcnt[p[0]] += 1
            # the two points of the row: their line is the row itself (irrelevant for later rows)
            done += rows[y]
    return tot / orders, totc / orders

for n in [int(a) for a in sys.argv[1:]] or [8, 9, 10, 11]:
    b = np.fromfile(f"{here}/visionary_T014_vsol_{n}.bin", dtype=np.uint8).reshape(-1, 2 * n, 2)
    Z = len(b); lnM = log(M(n))
    Fs = []; Fc = []
    for s in b:
        f, fc = F(n, [tuple(map(int, p)) for p in s], 40)
        Fs.append(f); Fc.append(fc)
    Fs = np.array(Fs); Fc = np.array(Fc)
    print(f"n={n}: Z={Z} lnZ={log(Z):.3f} | entropy bound E[F]={Fs.mean():.3f} (min {Fs.min():.2f}, max {Fs.max():.2f}) "
          f"| loss E[F]-lnZ={Fs.mean()-log(Z):.3f} | lnM={lnM:.3f}, cols-only bound={Fc.mean():.3f} "
          f"| secant saving (cols-only - F) = {Fc.mean()-Fs.mean():.3f}, needed lnM-lnZ = {lnM-log(Z):.3f}")
