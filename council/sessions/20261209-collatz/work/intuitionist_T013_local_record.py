"""INTUITIONIST T013 (b4): the resonant character is carried by LOCAL records.
Event E_c(h): x_{k-r} <= 2^c x_k for all 1<=r<=h (odd-to-odd Syracuse steps): the present is, up to 2^c, the
maximum of the last h values = by time reversal (Feller duality) the reversed walk hugs below the critical line.
Prediction: the mean of e(2^s x_k/3^h) is concentrated on E_c (|mean| on E_c of order 1, on the complement
~noise), for a suitable c (the offset n log2 3 - s ~ 6.5 suggests c<0 is the relevant tolerance)."""
import random, cmath, math
from collections import deque
random.seed(11)
def run(h, s, cs, NORB=3000):
    M = 3**h; w = pow(2, s, M)
    acc = {c: [0j, 0, 0j, 0] for c in cs}; tot = 0j; ntot = 0
    for _ in range(NORB):
        x = random.getrandbits(100) | (1 << 100) | 1; past = deque(maxlen=h); k = 0
        while x > 2**20 and k < 3000:
            past.append(x)
            x = 3*x + 1; x >>= (x & -x).bit_length() - 1; k += 1
            if k > 2*h:
                ph = cmath.exp(2j*math.pi*((w*(x % M)) % M)/M); tot += ph; ntot += 1
                lr = math.log2(max(past)) - math.log2(x)
                for c in cs:
                    a = acc[c]
                    if lr <= c: a[0] += ph; a[1] += 1
                    else: a[2] += ph; a[3] += 1
    print(f"h={h} s={s}: steps {ntot}, |mean|_all={abs(tot)/ntot:.5f}")
    for c in cs:
        a = acc[c]
        print(f"   c={c:+5.1f}: P(E_c)={a[1]/ntot:.4f}  |mean|_E={abs(a[0])/max(1,a[1]):.4f}  "
              f"share of total mean carried by E_c: {abs(a[0])/abs(tot):.3f}   |mean|_notE={abs(a[2])/max(1,a[3]):.5f}")
for h, s in [(10, 12), (14, 17)]:
    run(h, s, [0, 1, 2, 3, 4, 5, 6, 8])
