# SKEPTIC T023: independent audit of the Craftsman's HD census for K<=3161 (C=17).
# (1) recompute the plan from scratch with exact integer arithmetic for b|D and a DIFFERENT X* computation
#     (no monotone 'break': scan all m in 1..K-1); (2) check every needed (b,sign) has a DONE line with N >= need
#     and unresolved=0; (3) recompute max min|x|/b with REDUCED denominator from the C lines.
import sys, math, re
from fractions import Fraction
from mpmath import mp, mpf, log, exp
mp.dps = 40
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 3161
C = float(sys.argv[3]) if len(sys.argv) > 3 else 17
L2, L3 = log(2), log(3)
need = {}
for K in range(2, KMAX + 1):
    for m in range(1, K):
        df = K * 0.6931471805599453 - m * 1.0986122886681098
        if abs(df) > m * 0.999 * math.log1p(1 / (3 * C)): continue   # then X* < C for either sign of d
        d = K * L2 - m * L3
        if abs(d) < mpf(10) ** -30: continue  # impossible (2^K != 3^m)
        X = 1 / (3 * (exp(d / m) - 1)) if d > 0 else 1 / (3 * (1 - exp(d / m)))
        if X <= C: continue
        D = abs(2 ** K - 3 ** m); s = 1 if d > 0 else -1
        bmax = int(X / C)
        for b in range(1, bmax + 1):
            if b % 2 == 0 or b % 3 == 0 or D % b: continue
            if X > need.get((b, s), (0,))[0]: need[(b, s)] = (float(X), K, m)
print("needed (b,sign) pairs:", len(need))
done = {}; cyc = []
for line in open(sys.argv[2]):
    t = line.split()
    if t[0] == 'DONE':
        b, s, N = int(t[1]), int(t[2]), int(t[3]); u = int(t[5].split('=')[1]); done[(b, s)] = (N, u)
    elif t[0] == 'C':
        b, s, n, K, m, mx, g = int(t[1]), int(t[2]), int(t[3]), int(t[4]), int(t[5]), float(t[6]), int(t[7])
        cyc.append((b, s, n, K, m, g))
    elif t[0] == 'U': print("UNRESOLVED", line.strip())
bad = 0
for key, (X, K, m) in sorted(need.items()):
    req = key[0] * X
    if key not in done: print("MISSING", key, X, K, m); bad += 1
    elif done[key][0] < req or done[key][1] != 0: print("SHORT/UNRES", key, done[key], req); bad += 1
print("missing or short pairs:", bad, "  extra pairs searched:", len(set(done) - set(need)))
best = []
for b, s, n, K, m, g in cyc:
    br = b // math.gcd(n, b)                 # reduced denominator
    x = Fraction(n, b)
    best.append((float(x / br), x * s, br, K, m))
best = sorted(set(best), key=lambda r: -r[0])
print("top ratios min|x|/b_reduced (x signed):")
for r in best[:8]: print("  %.4f  x=%s  b=%d  (K,m)=(%d,%d)" % (r[0], r[1], r[2], r[3], r[4]))
