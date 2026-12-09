"""SKEPTIC T019: repaired d=7 example. w' = theta_1(theta_10(u*)), u* = BK extremal Sturmian word (slope (sqrt10-2)/3=[0;2,1,1,..], rho=1/3),
theta_a: 0 -> 0^{a-1}1, 1 -> 0^a 1 (slope g -> 1/(a+g)).  So w' is Sturmian of slope [0;1,10,(2,1,1)^inf] = alpha'.
Recover its mechanical intercept from the prefix constraints and compute r(n)/n and the d=7 ledger F(n)=n-(kappa-1)(r(n)-n)."""
import mpmath as mp, sys
sys.argv = sys.argv[:1]
from skeptic_T019_rep import word, rfun, cf_val
mp.mp.dps = 120
bk = (mp.sqrt(10)-2)/3
def theta(w, a):
    m = {48: b"0"*(a-1)+b"1", 49: b"0"*a+b"1"}
    return b"".join(m[c] for c in w)
us = word(bk, mp.mpf(1)/3, 1_100_000)
w = theta(theta(us, 10), 1)[:4_000_000]
al = cf_val([0,1,10],[2,1,1]); k7 = float(al*mp.log(7,2))
ones = w.count(b"1"); print(f"len={len(w)}, density={ones/len(w):.9f}, alpha'={mp.nstr(al,10)}, kappa7={k7:.6f}, kappa7/(kappa7-1)={k7/(k7-1):.6f}")
# intercept interval, exact integers over ALL letters: c_k*S - k*A <= rho*S < (c_k+1)*S - k*A  (A = floor(alpha*S), error < k/S)
S = 2**380; A = int(mp.floor(al*S)); lo = -10*S; hi = 10*S; c = 0
for k in range(len(w)):
    v = c*S - k*A
    if v > lo: lo = v
    if v + S < hi: hi = v + S
    c += w[k]-48
print(f"mechanical (lower) intercept of w' (all {len(w)} constraints): rho' in [{mp.nstr(mp.mpf(lo)/S,15)}, {mp.nstr(mp.mpf(hi)/S,15)}), width {mp.nstr(mp.mpf(hi-lo)/S,3)}")
r = rfun(w); nmax = max(r); k = 10
while 2**(k+1) <= nmax:
    blk = range(2**k, 2**(k+1)); mn = min((r[n]/n, n) for n in blk); F = max(n-(k7-1)*(r[n]-n) for n in blk)
    print(f"  n in [2^{k},2^{k+1}): min r(n)/n = {mn[0]:.6f} at n={mn[1]} | d=7 max F = {F:.1f}"); k += 1
# also directly the mechanical word with that intercept (midpoint), as cross-check
rho = mp.mpf(lo+hi)/(2*S); w2 = word(al, rho, 4_000_000)
print(f"mechanical word with rho=midpoint equals w' on 4e6 letters: {w2 == w}")
