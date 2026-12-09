"""SKEPTIC T019: independent check of the certified phi(m) (craftsman_T016_phi_600.json) and of (B) >= |mu^_n(2^s)|.
Independent algorithm: f_m(xi)=E e(xi X_m/3^m) on all xi mod 3^m via X_m = 2^{-G}(1+3X'_{m-1}):
 f_m(xi) = sum_{r=1}^{p} 2^{-r} e(xi 2^{-r}/3^m) f_{m-1}(xi 2^{-r} mod 3^{m-1}) / (1-2^{-p}),  p = 2*3^{m-1} (period of 2^{-1} mod 3^m)."""
import numpy as np, json, math
ph = {int(k): v for k, v in json.load(open("craftsman_T016_phi_600.json")).items()}
f = np.ones(1, dtype=complex); F = {0: f}
for m in range(1, 9):
    N = 3**m; p = 2*3**(m-1); inv2 = pow(2, -1, N)
    xi = np.arange(N, dtype=np.int64); acc = np.zeros(N, dtype=complex)
    cur = xi.copy()
    for r in range(1, p+1):
        cur = (cur*inv2) % N
        acc += 2.0**(-r) * np.exp(2j*np.pi*cur/N) * F[m-1][cur % (N//3)]
    F[m] = acc/(1-2.0**(-p))
    phi = F[m][1]; c = complex(ph[m]["re"], ph[m]["im"])
    print(f"m={m}: phi exact-recursion {phi:.15f}  certified-mid {c:.15f}  |diff|={abs(phi-c):.2e}  |phi|={abs(phi):.6e} <= abs_upper {ph[m]['abs_upper']:.6e}: {abs(phi)<=ph[m]['abs_upper']*(1+1e-12)}")
# (B) vs truth for n<=8, all s <= n log2 3
w = [1.0]+[min(1.0, ph[i]["abs_upper"]) for i in range(1, 601)]
worst = 0; bad = 0; cnt = 0
for n in range(1, 9):
    N = 3**n
    for s in range(0, int(math.floor(n*math.log2(3)))+1):
        true = abs(F[n][pow(2, s, N)])
        B = sum(math.comb(s, j-1)/2**s * w[n+1-j] for j in range(1, n+1)) + sum(math.comb(s, k) for k in range(n, s+1))/2**s
        cnt += 1; bad += true > B*(1+1e-12); worst = max(worst, true/B)
print(f"(B) >= |mu^_n(2^s)|: {cnt} pairs n<=8, violations {bad}, max |mu^|/B = {worst:.4f}")
