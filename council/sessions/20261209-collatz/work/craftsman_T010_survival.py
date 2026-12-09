"""CRAFTSMAN T010: compare the certified R(n) with the W_1 survival probability
   p(j) = P( 3^{m_k} >= 2^k for all 1<=k<=j )   (random parity word, m_k = #odd among first k; ARCHITECT's W_1 at depth j)
at depth j = round(n log2 3), and with the pure law n^{-3/2} 3^{-(1-H(theta)) n}."""
import json, math, glob, sys
import numpy as np
from fractions import Fraction
LOG23 = math.log2(3); th = 1/LOG23
H = -th*math.log2(th) - (1-th)*math.log2(1-th); cinf = (1-H)*math.log(3)
def survival(J):
    # exact DP in integers: counts of words of length k with m odd, all prefixes surviving
    p = {}; cnt = {0: 1}
    for k in range(1, J+1):
        new = {}
        for m, c in cnt.items():
            for mm in (m, m+1):
                if 3**mm >= 2**k: new[mm] = new.get(mm, 0) + c
        cnt = new; p[k] = sum(cnt.values()) / 2**k
    return p
res = {}
for f in glob.glob('craftsman_T010_cert_*.json'):
    res.update({int(k): v for k, v in json.load(open(f)).items()})
N = sorted(res); print(f"certified n: {N[0]}..{N[-1]} ({len(N)} values), all L>0: {all(res[n]['ok'] for n in N)}")
p = survival(int(N[-1]*LOG23)+3)
print(f"1-H(theta) = {1-H:.6f} bits;  c_inf = (1-H) ln 3 = {cinf:.6f}")
print("   n      L(n)        L*n^1.5*e^{c n}   L/p(round(n log2 3))   local rate (n-20,n)")
for n in [10, 20, 40, 60, 80, 100, 150, 200, 250, 300, 350, 400, 450, 500]:
    if n not in res: continue
    L = res[n]['L']; j = round(n*LOG23)
    lr = (math.log(res[n-20]['L']) - math.log(L))/20 if n-20 in res else float('nan')
    print(f"{n:5d}  {L:.4e}   {L*n**1.5*math.exp(cinf*n):8.4f}        {L/p[j]:8.4f}            {lr:.5f}")
# free fit log L = a - b log n - c n  on n in [100, max]
nn = np.array([n for n in N if n >= 100]); y = np.log([res[n]['L'] for n in nn])
X = np.vstack([np.ones_like(nn, dtype=float), -np.log(nn), -nn]).T
coef, *_ = np.linalg.lstsq(X, y, rcond=None); print("free fit n>=100: K=%.3f beta=%.3f c=%.5f" % (math.exp(coef[0]), coef[1], coef[2]))
X2 = np.vstack([np.ones_like(nn, dtype=float), -nn]).T
y2 = y + 1.5*np.log(nn); coef2, *_ = np.linalg.lstsq(X2, y2, rcond=None); print("beta=3/2 fixed: c=%.5f" % coef2[1])
# rigorous-range summaries
best = min(math.log(res[n]['L'])/(-n) for n in N if n >= 1)
print("max_n -log L(n)/n over certified range = %.5f  (so M(n) >= e^{-%.4f n} for all certified n)" %
      (max(-math.log(res[n]['L'])/n for n in N), max(-math.log(res[n]['L'])/n for n in N)))
k = min(res[n]['L']*n**1.5*3**((1-H)*n) for n in N); print("min_n L(n) n^{3/2} 3^{(1-H)n} = %.4f" % k)
kk = min(res[n]['L']*math.exp(0.0575*n) for n in N); print("min_n L(n) e^{0.0575 n} = %.5f" % kk)
