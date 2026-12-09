"""INTUITIONIST, opening idea: the three-place ledger (R, Z_2, Z_3) of a Collatz orbit.
Accelerated map T(x) = x/2 (even), (3x+1)/2 (odd).
Checks:
 (1) exact identities: x_k mod 3^h depends only on the positions of the last h odd steps;
     after the tape is read (n < 2^k (1-2^-m)), x_k < 3^m, so x_k is the least residue of a pure function of history.
 (2) past/future independence along orbits in the POST-READING regime (k > log2 n): joint law of
     (x mod 27 [the 3-adic past], x mod 16 [the next 4 parities = 2-adic future]).
 (3) feedback test: P(next step odd | #odd in last w steps).
 (4) extreme-value test: max #odd in windows of length t per orbit, vs i.i.d. fair coins of same lengths.
"""
import random, math, sys
from collections import Counter, defaultdict
random.seed(20261209)

def T(x): return x >> 1 if x % 2 == 0 else (3*x+1) >> 1

# ---- (1) identities
def hist_residue(par, h):
    # x_k mod 3^h from parity history only: x_k = 3^m n/2^k + sum_j [odd at j] 3^{a_j}/2^{k-j}
    k = len(par); M = 3**h; inv2 = pow(2, -1, M)
    r = 0; a = 0
    for j in range(k-1, -1, -1):     # walk backward: a_j = # odd steps after j
        if par[j]:
            if a < h: r = (r + pow(3, a, M) * pow(inv2, k-j, M)) % M
            a += 1
    return r
bad = 0; badlr = 0; tested = 0
for _ in range(2000):
    n = random.getrandbits(40) | 1
    x = n; par = []
    for k in range(1, 120):
        par.append(x & 1); x = T(x)
        m = sum(par)
        for h in (1, 2, 3, 5, 8):
            if m >= h:
                tested += 1
                if x % 3**h != hist_residue(par, h): bad += 1
        if n < 2**k * (1 - 2.0**-m) and m > 0 and not x < 3**m: badlr += 1
        if x == 1: break
print(f"(1) history-residue identity: {tested} tests, {bad} failures; least-residue (x_k<3^m post-reading) failures: {badlr}")

# ---- (2)-(4) post-reading statistics
L = 64; NORB = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
STRIDE = int(sys.argv[2]) if len(sys.argv) > 2 else 12
joint = Counter(); fb = defaultdict(lambda: [0, 0]); W = 16
tw = 40; maxw_orbit = []; lengths = []
total_odd = 0; total = 0; starts = []
for _ in range(NORB):
    n = random.getrandbits(L) | (1 << L)
    x = n; k = 0; par = []
    while True:
        k += 1; x = T(x)
        if x < 2**24: break
        if k == L + 7: start_log = math.log2(x)
        if k > L + 6:                      # post-reading regime
            p = x & 1
            if k % STRIDE == 0: joint[(x % 27, x % 16)] += 1   # stride: decorrelate samples
            if len(par) >= W:
                c = sum(par[-W:]); fb[c][0] += p; fb[c][1] += 1
            par.append(p); total_odd += p; total += 1
    if len(par) >= tw:
        s = sum(par[:tw]); best = s
        for i in range(tw, len(par)):
            s += par[i] - par[i-tw]; best = max(best, s)
        maxw_orbit.append(best); lengths.append(len(par)); starts.append(start_log)
print(f"(2) post-reading steps: {total}, odd fraction {total_odd/total:.5f} (random model 0.5)")
units = [r for r in range(27) if r % 3]
tot = sum(joint.values())
assert all(r % 3 for (r, _) in joint)    # never divisible by 3 after first odd step
rowm = Counter(); colm = Counter()
for (r, f), o in joint.items(): rowm[r] += o; colm[f] += o
chi = 0
for r in units:
    for f in range(16):
        e = rowm[r]*colm[f]/tot; chi += (joint[(r, f)]-e)**2/e
dof = (len(units)-1)*15
print("    marginal of x mod 3 (past):", {r: round(sum(rowm[q] for q in units if q % 3 == r)/tot, 4) for r in (1, 2)},
      "(stationary history chain predicts 1/3, 2/3)")
print("    marginal of x mod 16 (future): max |freq-1/16| =", round(max(abs(colm[f]/tot-1/16) for f in range(16)), 5))
print(f"    INDEPENDENCE test past (x mod 27) vs future (x mod 16): chi^2 = {chi:.1f} on {dof} dof "
      f"(z = {(chi-dof)/math.sqrt(2*dof):.2f})")
print(f"(3) feedback: P(next odd | c odd among last {W} steps)")
for c in sorted(fb):
    o, t = fb[c]
    if t > 2000: print(f"    c={c:2d}: {o/t:.4f}  (n={t}, sd={0.5/math.sqrt(t):.4f})")
# random-model null: log2-size walk, +log2(3/2) or -1 with fair coins, same start and same stopping rule (< 24 bits)
cmax = []; clen = []
for st in starts:
    y = st; seq = []
    while True:
        b = random.getrandbits(1); y += math.log2(1.5) if b else -1.0
        if y < 24: break
        seq.append(b)
    clen.append(len(seq))
    if len(seq) < tw: continue
    s_ = sum(seq[:tw]); best = s_
    for i in range(tw, len(seq)):
        s_ += seq[i] - seq[i-tw]; best = max(best, s_)
    cmax.append(best)
print(f"    lengths: collatz mean {sum(lengths)/len(lengths):.1f}, max {max(lengths)};  random model mean {sum(clen)/len(clen):.1f}, max {max(clen)}")
co, cc = Counter(maxw_orbit), Counter(cmax)
print(f"(4) max #odd in a window of {tw} steps, per orbit (post-reading), Collatz vs random-model walk (same start, same stopping rule):")
for v in sorted(set(co) | set(cc)):
    if v >= 24: print(f"    {v}: collatz {co[v]:6d}   model {cc[v]:6d}")
print(f"    mean: collatz {sum(maxw_orbit)/len(maxw_orbit):.3f}  model {sum(cmax)/len(cmax):.3f}")
