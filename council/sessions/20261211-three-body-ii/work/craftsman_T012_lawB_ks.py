"""CRAFTSMAN T012: Law B with the Kapela-Simo twist matrix (SCHOLAR T010), no free parameter, off the nu1 family.
Kapela-Simo normal form of the return map of the eight: z_j -> z_j exp 2 pi i (alpha_j + d_j1 I_1 + d_j2 I_2),
d11 = -37.610, d12 = d21 = 3.5110, d22 = 0.0821 (as read by the SCHOLAR; d22 in 0.081..0.082).
Exact-symplectic bookkeeping: a (p1,p2)/k periodic point on the torus (I1,I2) has reduced action k W8 + s k pi I.dI, and
T = W/(2|E|) at fixed energy, so   e := T*/(k T8*) - 1 = s C (I.dI),  C = pi |h|^{1/2}/(2 T8*)  (h = -1.2929708570: K-S energy),
s = +1 if K-S's complex coordinates are positively oriented for p dq, s = -1 if not.  Frequency offsets: (x, y) = d I.
PURE nu2 FAMILY (I1 = 0):  y = d22 I2,  e = s C y^2 / d22.   PURE nu1 FAMILY (I2 = 0):  e = s C x^2/d11  (T002 fit: +0.005138 x^2).
The nu1 family has e > 0 with d11 < 0, so s = -1; then the nu2 family must have e = -(C/d22) y^2 < 0."""
import csv, numpy as np
from mpmath import mp, mpf
mp.dps = 34
D = '../../20261210-three-body/work/data/'
T8 = mpf('0.92376812507245496961702104423909e1'); nu1, nu2 = 0.00842272, 0.29809253
h = 1.2929708570; C = np.pi*np.sqrt(h)/(2*float(T8)); d11, d12, d22 = -37.610, 3.5110, 0.0821
print(f"C = {C:.6f};  nu1 family: C/|d11| = {C/abs(d11):.6f} (T002 fit 0.005138);  nu2 family prediction: e/y^2 = -C/d22 = {-C/d22:.4f}  (d22=0.081: {-C/0.081:.4f}, 0.082: {-C/0.082:.4f})")
seen = {}
for fn in ['sofia_sat821.csv', 'sofia_chor462.csv']:
    for r in csv.DictReader(open(D+fn)):
        k = int(r['k']); e = float(mpf(r['Tstar'])/(k*T8)-1)
        if k > 1: seen.setdefault((k, round(e*1e13)), (k, e, int(r['stable']), fn[6:9]))
rows = sorted(seen.values())
print("pure-nu2 candidates: p = floor(k nu2) or ceil, y = p/k - nu2;  listed: the catalogue orbit(s) of that k whose e/y^2 is nearest the prediction")
print("    k   p     y           e_pred        e_cat        e_cat/y^2   ratio cat/pred  stable")
out = []
for k in sorted(set(r[0] for r in rows)):
    for p in (int(np.floor(k*nu2)), int(np.ceil(k*nu2))):
        y = p/k-nu2
        if abs(y) > 0.02 or np.gcd(p, k) != 1: continue
        ep = -C/d22*y*y
        best = min((r for r in rows if r[0] == k), key=lambda r: abs(r[1]/ep-1))
        out.append((k, p, y, ep, best[1], best[1]/y**2, best[1]/ep, best[2]))
good = [o for o in out if abs(o[6]-1) < 0.25]
for o in good: print(f"  {o[0]:4d} {o[1]:3d}  {o[2]:+.6f}  {o[3]:+.4e}  {o[4]:+.4e}  {o[5]:+8.4f}   {o[6]:.4f}        {o[7]}")
print(f"matches within 25%: {len(good)} of {len(out)} (k,p) pairs tried; of them y<0: {sum(o[2]<0 for o in good)}, y>0: {sum(o[2]>0 for o in good)}")
# control: how often would a random e-value of the same k fall within 25% by chance?  count catalogue orbits per k
import collections
cnt = collections.Counter(r[0] for r in rows); print("orbits per k among the matched k:", {o[0]: cnt[o[0]] for o in good})
# fit e/y^2 = c0 + c1 y on the y<0 matches: c0 is the measured -C/d22
g = [o for o in good if o[2] < 0]
if len(g) >= 3:
    Y = np.array([o[2] for o in g]); R = np.array([o[5] for o in g]); c = np.polyfit(Y, R, 1)
    print(f"fit on y<0 matches: e/y^2 = {c[1]:.4f} + {c[0]:.2f} y   ->  measured d22 = C/|c0| = {C/abs(c[1]):.5f}  (Kapela-Simo, as read: 0.081-0.082)")
# no selection: the convergent-like k of nu2 = 0.29809253 (continued fraction and mediants), every catalogue orbit of that k
print("\nall catalogue orbits at the best rational approximations of nu2 (no selection): k, p, y, then e/y^2 of every orbit of that k [stable flag]")
for k, p in [(7, 2), (10, 3), (17, 5), (27, 8), (37, 11), (47, 14), (57, 17), (104, 31), (151, 45), (161, 48)]:
    y = p/k-nu2; rs = [r for r in rows if r[0] == k]
    print(f"  k={k:3d} p={p:2d} y={y:+.3e} pred e={-C/d22*y*y:+.3e}: " + (" ".join(f"{r[1]/y**2:+.3f}[{r[2]}]" for r in rs) if rs else "not in the catalogues"))
