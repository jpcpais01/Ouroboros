# CRAFTSMAN T028 (a, floor): how low does T*/n_s go, and toward what?  Euler set (stutter-free, distinct T*).
# Digits a_j = cutting-letter run lengths (T020 A1).  Episode law (Heretic T019): long run of a turns costs
# F(a) ~ pi a/4 + (3/2)(pi a/4)^{1/3} K^{2/3} + ...,  K = 2 pi/sqrt3, so inf T*/n_s = pi/4 would be approached like a^{-2/3}.
# usage: python3 craftsman_T028_floor.py
import numpy as np, collections
nums = [l.split() for l in open('/tmp/sofia/e_100_12431.txt') if l.strip()]
syz = [l.split() for l in open('/tmp/sofia/e_syz_12431.txt') if l.strip()]
def digits(s):
    n = len(s); eps = [((1 if (s[(i+1) % n]-s[i]) % 3 == 1 else -1) * (1 if i % 2 == 0 else -1)) for i in range(n)]
    if all(e == eps[0] for e in eps): return None
    k = next(i for i in range(n) if eps[i] != eps[i-1]); e = eps[k:] + eps[:k]; runs = []; c = 1
    for i in range(1, n):
        if e[i] == e[i-1]: c += 1
        else: runs.append(c); c = 1
    return runs + [c]
seen = set(); rows = []
for (vx, vy, T, Ts), (raw, c) in zip(nums, syz):
    key = round(float(Ts), 7)
    if key in seen: continue
    seen.add(key); s = [int(x) for x in raw[:-1]]; n = len(s)
    if any(s[i] == s[(i+1) % n] for i in range(n)): continue
    a = digits(s)
    if a is None: continue
    rows.append((float(Ts), n, a))
F = lambda a: ((np.pi*a/4)**(2/3) + (2*np.pi/np.sqrt(3))**(2/3))**1.5
print(f"stutter-free orbits {len(rows)}; pi/4 = {np.pi/4:.4f}")
print(" a_max  N   min T*/n_s  median T*/n_s   min (T*/n_s)/(pi/4)   F(a)/a at a=a_max")
by = collections.defaultdict(list)
for Ts, n, a in rows: by[min(max(a), 40)].append((Ts/n, Ts, n, a))
for m in sorted(by):
    q = np.array([x[0] for x in by[m]])
    print(f" {m:4d} {len(q):5d}   {q.min():.4f}      {np.median(q):.4f}        {q.min()/(np.pi/4):.3f}            {F(m)/m:.4f}")
# asymptote of the lower envelope m(a) = min T*/n_s over orbits with a_max = a:  fit m(a) = r_inf + C a^{-p}
from scipy.optimize import curve_fit
A = np.array([m for m in sorted(by) if m >= 6 and m < 40]); M = np.array([min(x[0] for x in by[m]) for m in A])
for p in (2/3, None):
    if p: f = lambda a, r, C: r + C*a**(-2/3); po, pc = curve_fit(f, A, M, p0=(0.8, 3)); lab = "p=2/3 fixed"
    else: f = lambda a, r, C, q: r + C*a**(-q); po, pc = curve_fit(f, A, M, p0=(0.8, 3, 0.67), maxfev=20000); lab = "p free"
    print(f"lower envelope fit ({lab}, a=6..31): r_inf = {po[0]:.4f} +- {np.sqrt(pc[0,0]):.4f}  (pi/4 = {np.pi/4:.4f}); params {np.round(po,4)}; rms {np.sqrt(np.mean((f(A,*po)-M)**2)):.4f}")
# a cleaner per-syzygy floor: marginal cost of one more turn inside a long run, from pairs of orbits whose digit
# necklaces differ by +2 in one digit only (same parity), within the Euler set
nk = {}
for Ts, n, a in rows:
    nk.setdefault(tuple(a), []).append(Ts)
def canon(a):
    m = len(a); return min(tuple(a[i:]+a[:i]) for i in range(m))
can = {}
for Ts, n, a in rows: can.setdefault(canon(a), []).append(Ts)
inc = collections.defaultdict(list)
import itertools
for key, Tl in can.items():
    a = list(key); m = len(a)
    for j, k in itertools.combinations_with_replacement(range(m), 2):
        if min(a[j], a[k]) < 4: continue
        for dj in (1, 2):
            b = a.copy(); b[j] += dj; b[k] += dj; kb = canon(b)
            if kb in can: inc[min(a[j], a[k], 30)].append((np.median(can[kb]) - np.median(Tl))/(2*dj))
print("\nmarginal cost per added turn, dT*/dn_s when one or two digits >= a grow by 1 or 2 each, rest of necklace fixed, vs F'(a) and pi/4:")
Fp = lambda a: np.pi/4*np.sqrt(1+((2*np.pi/np.sqrt(3))/(np.pi*a/4))**(2/3))
for a in sorted(inc):
    if len(inc[a]) >= 3: print(f"   a={a:2d} N={len(inc[a]):4d} median {np.median(inc[a]):.4f}   F'(a+1) = {Fp(a+1):.4f}")
# fit the marginal cost: m(a) = r_inf * sqrt(1 + (b/(a+1))^{2/3}), weights N; Kepler/episode law predicts
# r_inf = pi/4, b = K/(pi/4) = 8/sqrt3 = 4.6188
Aa = np.array([a for a in sorted(inc) if len(inc[a]) >= 3]); Mm = np.array([np.median(inc[a]) for a in Aa]); Nn = np.array([len(inc[a]) for a in Aa])
g = lambda a, r, b: r*np.sqrt(1+(b/(a+1))**(2/3))
po, pc = curve_fit(g, Aa, Mm, p0=(0.8, 4.6), sigma=1/np.sqrt(Nn))
print(f"\nfit marginal cost: r_inf = {po[0]:.4f} +- {np.sqrt(pc[0,0]):.4f} (pi/4 = {np.pi/4:.4f}),  b = {po[1]:.3f} +- {np.sqrt(pc[1,1]):.3f} (8/sqrt3 = {8/np.sqrt(3):.3f})")
r1 = np.sum(Nn*Mm/Fp(Aa+1))/np.sum(Nn)
print(f"shape fixed to F': amplitude median/F' (N-weighted) = {r1:.4f}  ->  r_inf = {r1*np.pi/4:.4f}")
