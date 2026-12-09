"""INTUITIONIST T013 (b3): Feller-duality picture tested on GENUINE Syracuse orbits.
Claim: the resonant character e(2^s x/3^h) (s = CRAFTSMAN's argmax for level h) has |mean| of order 1 on
orbit values x_k that are running RECORDS (x_k > all earlier values of the orbit), and is ~0 elsewhere;
the unconditional mean is then ~ P(record-type past) ~ 3^{-(1-H)h}.  Odd-to-odd Syracuse map, random
odd starts in [2^80, 2^81), steps after k > 2h (so x mod 3^h is fixed by the last h odd steps, ledger lemma)."""
import random, cmath, math
random.seed(7)
SH = {6: 7, 8: 9, 10: 12, 12: 15, 13: 16, 14: 17, 15: 18}
for h, s in [(8, 9), (10, 12), (12, 15), (14, 17)]:
    M = 3**h; w = pow(2, s, M)
    acc = {True: [0j, 0], False: [0j, 0]}
    for _ in range(4000):
        x = random.getrandbits(80) | (1 << 80) | 1; mx = x; k = 0
        while x > 1 and k < 2000:
            x = 3*x + 1; x >>= (x & -x).bit_length() - 1; k += 1
            rec = x > mx; mx = max(mx, x)
            if k > 2*h:
                ph = cmath.exp(2j*math.pi*((w*(x % M)) % M)/M)
                a = acc[rec]; a[0] += ph; a[1] += 1
    tot = acc[True][1] + acc[False][1]
    r = {b: (abs(acc[b][0])/max(1, acc[b][1])) for b in acc}
    print(f"h={h:2d} s={s:2d}: records {acc[True][1]:6d} ({acc[True][1]/tot:.4f})  |mean|_rec={r[True]:.4f}  "
          f"|mean|_nonrec={r[False]:.5f} (noise ~{1/math.sqrt(acc[False][1]):.5f})  "
          f"|mean|_all={abs(acc[True][0]+acc[False][0])/tot:.5f}")
