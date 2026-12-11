"""CRAFTSMAN T002: the satellite period law on the two Lyapunov families of the eight.
Prediction (first law in action-angle form, dT* = (1/2) sum_j I_j* dtheta_j):
   T*_sat/k - T*_8 = (pi^2/tau_jj) (p/k - nu_j)^2 + O(cubic)   on the family I_{other}=0,
i.e. e := T*/(k T8) - 1 = a_j (p/k - nu_j)^2 with ONE constant a_j per family.
Data: Hristov et al. 821 satellites + 462 trivial choreographies (30-digit T*)."""
import csv, collections, numpy as np
from mpmath import mpf, mp
mp.dps = 40
T8 = mpf('9.2376812507245496961702104423909692174138850395881431264638892770908713')
nu1, nu2 = 0.00842272, 0.29809253
W = 'council/sessions/20261210-three-body/work/data/'
rows = set()
for f in ('sofia_sat821.csv', 'sofia_chor462.csv'):
    for r in csv.DictReader(open(W + f)):
        k = int(r['k']); rows.add((k, float(mpf(r['Tstar']) / (k * T8) - 1), f[6:9]))
rows = sorted(rows)
print("== family 1 (nu1 mode): all satellites with e>0, x = 1/k - nu1 ==")
X, E = [], []
seen = set()
for k, e, f in rows:
    if e > 0 and k > 1 and (k, round(e, 16)) not in seen:
        seen.add((k, round(e, 16)))
        x = 1 / k - nu1
        print(f"k={k:4d} {f}  x={x:+.6f}  e={e:+.6e}  e/x^2={e/x**2:.6f}")
        if k > 100: X.append(x); E.append(e)
X, E = np.array(X), np.array(E)
A = np.vstack([X**2, X**3]).T
c, res, *_ = np.linalg.lstsq(A, E, rcond=None)
print(f"fit e = a x^2 + b x^3 on k>100: a={c[0]:.6f}, b={c[1]:.4f}; max rel residual {np.max(np.abs(A@c-E)/E):.2e}  (n={len(X)})")
print(f"  => tau_11 = pi^2/(a T8) = {np.pi**2/(c[0]*float(T8)):.2f};  nu1 refit: zero of e at x=0 assumed")
# let nu1 float: e = a (1/k - nu)^2 + b(1/k-nu)^3 -> fit sqrt(e) linear in 1/k
s = np.sqrt(E); kk = np.array([1/(x+nu1) for x in X])
p = np.polyfit(1/kk, s, 1)
print(f"  free-nu1 check: sqrt(e) linear in 1/k has root at 1/k = {-p[1]/p[0]:.8f}  (Simo nu1 = {nu1})")

print("\n== family 2 (nu2 mode): for each k, satellites with |e/y^2 + c|, y = p2/k - nu2, y<0 ==")
cand = []
for k, e, f in rows:
    if k == 1: continue
    for p2 in (int(np.floor(k*nu2)),):
        y = p2 / k - nu2
        if y < 0: cand.append((k, p2, y, e, e / y**2))
r = np.array([c[4] for c in cand])
hist, edges = np.histogram(r, bins=np.linspace(-1.0, 0.3, 27))
for h, lo in zip(hist, edges): print(f"  e/y^2 in [{lo:+.2f},{lo+0.05:+.2f}): {h}")
print("members with -0.25 < e/y^2 < -0.05 and |y|<0.03:")
for k, p2, y, e, q in cand:
    if -0.25 < q < -0.05 and abs(y) < 0.03: print(f"   k={k:4d} p2={p2:3d} y={y:+.6f} e={e:+.4e} e/y^2={q:+.5f}")
