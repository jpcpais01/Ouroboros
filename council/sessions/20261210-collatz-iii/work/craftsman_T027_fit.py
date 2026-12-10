import numpy as np, math, sys
d = np.loadtxt(sys.argv[1]); m = d[:,0]; sup = d[:,4]; phi = d[:,3]
eta = 1 - (lambda p: -(p*math.log2(p)+(1-p)*math.log2(1-p)))(1/math.log2(3)); L = eta*math.log(3)
print("eta*ln3 =", L)
for a, b in [(40,100),(100,200),(150,300),(200,300)]:
    s = (m >= a) & (m <= b)
    # free fit: log sup = c - lam m - beta log m
    A = np.vstack([np.ones(s.sum()), -m[s], -np.log(m[s])]).T
    c, lam, beta = np.linalg.lstsq(A, np.log(sup[s]), rcond=None)[0]
    # fixed lam = eta ln3: beta
    y = np.log(sup[s]) + L*m[s]; B = np.vstack([np.ones(s.sum()), -np.log(m[s])]).T
    c2, beta2 = np.linalg.lstsq(B, y, rcond=None)[0]
    # e^{-c sqrt m} fit: log sup = c0 - g sqrt m - beta log m
    C = np.vstack([np.ones(s.sum()), -np.sqrt(m[s]), -np.log(m[s])]).T
    sol, res, *_ = np.linalg.lstsq(C, np.log(sup[s]), rcond=None)
    r1 = np.linalg.lstsq(A, np.log(sup[s]), rcond=None)[1]
    print(f"m in [{a},{b}]: free fit lam={lam:.5f} (eta ln3={L:.5f}) beta={beta:.3f} resid={r1}; fixed-lam beta={beta2:.3f} C={math.exp(c2):.3f}; sqrt-law g={sol[1]:.3f} beta={sol[2]:.2f} resid={res}")
# successive ratio
for a in [50,100,150,200,250,290]:
    i = int(a-1); print(a, "-(1/10)ln(sup(m+10)/sup(m)) =", -math.log(sup[i+10]/sup[i])/10, " phi decay per step (geom mean over 10):", math.exp(math.log(phi[i+10]/phi[i])/10))
