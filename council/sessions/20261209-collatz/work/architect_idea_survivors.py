"""ARCHITECT opening idea: size of the 'survivor' set S_j = {x mod 2^j : coefficient stopping time tau(x) > j}
for the accelerated map T(x) = x/2 (even), (3x+1)/2 (odd).
tau(x) > j  <=>  for every 1<=i<=j, 3^{m_i} > 2^i  (m_i = # odd steps among the first i), i.e. m_i > i*theta,
theta = log2/log3. Parity vectors of length j are in bijection with residues mod 2^j (Terras), so
|S_j| = # 0/1-strings of length j all of whose prefixes satisfy m_i > i*theta.
We (1) count it by DP, (2) cross-check by brute force over residues for small j, (3) fit the exponent
and compare with the large-deviation prediction H(theta) (binary entropy, bits)."""
import math
from fractions import Fraction
theta = math.log(2)/math.log(3)

def ok(m, i):  # 3^m > 2^i, exact
    return 3**m > 2**i

def dp_counts(J):
    # state: m (number of ones so far); prefix i
    cur = {0: 1}
    out = []
    for i in range(1, J+1):
        nxt = {}
        for m, c in cur.items():
            for b in (0, 1):
                mm = m + b
                if ok(mm, i):
                    nxt[mm] = nxt.get(mm, 0) + c
        cur = nxt
        out.append(sum(cur.values()))
    return out

def brute(j):
    cnt = 0
    for x in range(2**j):
        y, m, good = x, 0, True
        for i in range(1, j+1):
            if y % 2: y = (3*y+1)//2; m += 1
            else: y //= 2
            if not ok(m, i): good = False; break
        cnt += good
    return cnt

if __name__ == "__main__":
    c = dp_counts(2000)
    for j in range(1, 17):
        assert c[j-1] == brute(j), j
    print("brute-force check of DP for j=1..16: OK")
    H = -(theta*math.log2(theta) + (1-theta)*math.log2(1-theta))
    print(f"theta = {theta:.6f}, H(theta) = {H:.6f}, 1-H = {1-H:.6f}, 1/(1-H) = {1/(1-H):.3f}")
    for j in (100, 200, 500, 1000, 1500, 2000):
        e = math.log2(c[j-1])/j
        # local slope
        s = (math.log2(c[j-1]) - math.log2(c[j//2-1]))/(j - j//2)
        print(f"j={j:5d}  log2|S_j|/j = {e:.5f}   slope over [j/2,j] = {s:.5f}   density 2^-j|S_j| = 2^{math.log2(c[j-1])-j:.1f}")
