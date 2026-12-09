"""SKEPTIC T019: audit of CRAFTSMAN T018 Theorem U and its certified constant 0.834.
(1) identity e^{t*L}/z = 3^{-(1-H(log_3 2))} at 2e^{t*}-1=z=1/(L-1)  (mpmath, 60 digits)
(2) RIGOROUS recomputation of B(n,s) = sum_{k=0}^{n-1} C(s,k)2^{-s} w(n-k) + P(Bin(s,1/2)>=n) for all 1<=n<=600, 0<=s<=floor(n log2 3):
    exact integers (binomials exact, w(i) = abs_upper(i)*(1+2^-40) as exact dyadic rationals scaled by 2^E),
    comparison with 0.834*3^{-(1-H)n} in Arb ball arithmetic (upper(LHS) < lower(RHS)).
    The (1+2^-40) factor covers the round-to-nearest float() conversions in craftsman_T016_certify.py (<= 2 ulp).
(3) Theorem U inequality B(n,s) <= Phi_n(z) 3^{-(1-H)n} with MIDPOINT phi (sanity, float)."""
import json, math, sys, time
from fractions import Fraction
import mpmath as mp
from flint import arb, fmpz_poly, fmpz, ctx
mp.mp.dps = 60
L = mp.log(3)/mp.log(2); th = 1/L; H = -th*mp.log(th,2)-(1-th)*mp.log(1-th,2); z = 1/(L-1)
et = (1+z)/2
lhs = et**L/z; rhs = mp.power(3, -(1-H))
print(f"(1) z={mp.nstr(z,12)} sqrt3={mp.nstr(mp.sqrt(3),12)} L-1-1/sqrt3={mp.nstr(L-1-1/mp.sqrt(3),6)}  e^(tL)/z={mp.nstr(lhs,25)}  3^-(1-H)={mp.nstr(rhs,25)}  diff={mp.nstr(lhs-rhs,3)}  (1-H)ln3={mp.nstr((1-H)*mp.log(3),10)}")
ph = {int(k): v for k, v in json.load(open("craftsman_T016_phi_600.json")).items()}
M = 600; E = 1300
Wi = [0]*(M+1)
for i in range(1, M+1):
    w = min(Fraction(1), Fraction(ph[i]["abs_upper"]) * (1 + Fraction(1, 2**40)))
    v = w * 2**E; Wi[i] = -((-v.numerator)//v.denominator)   # ceil
Wpoly = fmpz_poly(Wi)
ctx.prec = 300
L2a = arb(3).log()/arb(2).log(); tha = 1/L2a
Ha = -(tha*tha.log() + (1-tha)*(1-tha).log())/arb(2).log()
rate = (1-Ha)*arb(3).log()
c834 = arb(834)/1000
worst = (0.0, None); viol = 0; count = 0; ratio = {}
t0 = time.time()
smax = math.floor(M*math.log2(3))
for s in range(0, smax+1):
    binom = [1]*(s+1)
    for k in range(1, s+1): binom[k] = binom[k-1]*(s-k+1)//k
    prod = fmpz_poly(binom) * Wpoly          # coeff n = sum_k C(s,k) W_{n-k}, n-k>=1
    # suffix sums of binomials for tails
    suf = [0]*(s+2)
    for k in range(s, -1, -1): suf[k] = suf[k+1] + binom[k]
    nmin = max(1, math.ceil(s/math.log2(3)) - 1)
    for n in range(nmin, M+1):
        if s > n*math.log2(3): continue    # float test; check borderline exactly below
        if 3**n < 2**s: continue           # exact: s <= n log2 3  <=>  2^s <= 3^n
        num = int(prod[n]) if n <= prod.degree() else 0
        num += (suf[n] if n <= s else 0) * 2**E
        B = arb(fmpz(num)) / arb(2)**(s+E)
        R = c834*(-(rate*n)).exp()
        count += 1
        q = float((B/((-(rate*n)).exp())).upper())
        if q > ratio.get(n, (0,0))[0]: ratio[n] = (q, s)
        if not (B.upper() < R.lower()): viol += 1
        if q > worst[0]: worst = (q, (n, s))
print(f"(2) checked {count} pairs (n,s), 1<=n<=600, 0<=s, 2^s<=3^n; violations of B<=0.834*3^-(1-H)n: {viol}; "
      f"max B*3^((1-H)n) = {worst[0]:.6f} at (n,s)={worst[1]}  [{time.time()-t0:.0f}s]")
for n in [1,2,3,10,50,100,200,300,400,500,600]:
    print(f"     n={n:4d}: max_s B*3^((1-H)n) = {ratio[n][0]:.6f} at s={ratio[n][1]}")
