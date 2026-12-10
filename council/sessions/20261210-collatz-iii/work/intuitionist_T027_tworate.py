# Two-rate principle (INTUITIONIST T027): coherent mass P(K_r>=j) vs generic mass
# G = sum_{m>=1} P(K_r=j-m) * c*3^{-m/2}  (RMS law, c=0.84 from intuitionist_T027_l2.out),
# maximised over r <= j*log2(3).  Also the corner condition.
from mpmath import mp, mpf, binomial, log, sqrt, nsum
mp.dps = 30
lam = log(3)/log(2)
H = lambda p: -p*log(p,2)-(1-p)*log(1-p,2)
eta = 1 - H(1/lam)
print("lambda-1 =", lam-1, " 3^{-1/2} =", 1/sqrt(3), " ratio =", (lam-1)*sqrt(3))
print("corner slopes (bits per unit kappa): -H'(1/lam) =", log((1-1/lam)/(1/lam),2)*-1, " vs log2(sqrt3) =", log(sqrt(3),2))
c = mpf('0.84')
for j in [20, 40, 100, 300, 1000, 3000]:
    best = None
    for r in range(int(lam*j)-12, int(lam*j)+1):
        P = lambda K: binomial(r, K)/mpf(2)**r
        coh = sum(P(K) for K in range(j, r+1))
        gen = sum(P(j-m)*c*mpf(3)**(-mpf(m)/2) for m in range(1, j+1))
        tot = coh+gen
        if best is None or tot > best[0]: best = (tot, r, coh, gen)
    tot, r, coh, gen = best
    print(f"j={j:5d} r*={r:5d} r*-lam j={float(r-lam*j):6.2f}  coh={float(coh):.3e} gen={float(gen):.3e} gen/coh={float(gen/coh):7.2f}  tot*3^(eta j)={float(tot*mpf(3)**(eta*j)):.3f}")

# variational exponent (per level, as a base-3 exponent) as a function of the generic rate rho
import numpy as np
lamf = float(lam)
def Hf(p): return 0.0 if p<=0 or p>=1 else -p*np.log2(p)-(1-p)*np.log2(1-p)
print("\nrho   sup-exponent (base 3, per level)   [eta =", float(eta), "]")
for rho in [0.45, 0.5, 0.55, 0.5774, 0.585, 0.60, 0.65, 0.70, 0.80]:
    best = -1e9
    for b in np.linspace(0.5, lamf, 400):
        for k in np.linspace(0.0, min(1.0, b), 400):
            if k/b > 0.5 or k >= 1.0 - 1e-12 or True:
                v = -b*(1-Hf(k/b)) + (1-k)*np.log2(rho) if k/b >= 0.5 else (1-k)*np.log2(rho)
                best = max(best, v)
    print(f"{rho:5.3f}  {-best/np.log2(3):.5f}")
