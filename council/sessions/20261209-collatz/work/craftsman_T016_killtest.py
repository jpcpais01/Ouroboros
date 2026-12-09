"""CRAFTSMAN T016: VISIONARY's kill test (T010).  R(n) for 1<=n<=1000 (float scan, certified pointwise by certL jobs).
(a) local rate r(n) = [ln R(n-50) - ln R(n+50)]/100 : constant (exponential) or falling like log n / n (quasi-polynomial)?
(b) fits: ln R = a - b ln n - c n   vs   ln R = a - A (ln n)^2 (twin form)
(c) resonances at n=3^j (81, 243, 729): residual of a smooth fit around them, compared with the residual spread.
(d) ratio R(n)/p(round(n log2 3)) (W_1 survival), C-004 prefactor."""
import json, math, glob
import numpy as np
L2 = math.log2(3); th = 1/L2; H = -th*math.log2(th)-(1-th)*math.log2(1-th); cinf = (1-H)*math.log(3)
R = {}
for f in glob.glob("craftsman_T016_scan_[ab].json"): R.update({int(k): v["R"] for k, v in json.load(open(f)).items()})
off = {}
for f in glob.glob("craftsman_T016_scan_[ab].json"): off.update({int(k): v["off"] for k, v in json.load(open(f)).items()})
N = sorted(R); lr = {n: math.log(R[n]) for n in N}
print(f"n range {N[0]}..{N[-1]}, R(1000) = {R[1000]:.6e}, any edge hits: see logs")
print("\n(a) local rate (window +-50)   [C-004: c_inf = %.5f;  quasi-poly twin would fall ~ 2a ln n/(n ln2^2)]" % cinf)
for n in [100, 200, 300, 400, 500, 600, 700, 800, 900, 950]:
    print(f"  n={n:4d}  r={(lr[n-50]-lr[n+50])/100:.5f}   r - c_inf = {(lr[n-50]-lr[n+50])/100 - cinf:+.5f}")
nn = np.array([n for n in N if n >= 100], float); y = np.array([lr[int(n)] for n in nn])
X = np.vstack([np.ones_like(nn), -np.log(nn), -nn]).T; co, res1, *_ = np.linalg.lstsq(X, y, rcond=None)
X2 = np.vstack([np.ones_like(nn), -np.log(nn)**2]).T; co2, res2, *_ = np.linalg.lstsq(X2, y, rcond=None)
X3 = np.vstack([np.ones_like(nn), -1.5*np.log(nn), -nn]).T
y3 = y + 1.5*np.log(nn); co3, *_ = np.linalg.lstsq(np.vstack([np.ones_like(nn), -nn]).T, y3, rcond=None)
print(f"\n(b) fit n>=100: ln R = {co[0]:.3f} - {co[1]:.3f} ln n - {co[2]:.6f} n   rms resid {math.sqrt(res1[0]/len(nn)):.4f}")
print(f"    beta=3/2 fixed: c = {co3[1]:.6f}")
print(f"    quasi-poly fit:  ln R = {co2[0]:.3f} - {co2[1]:.4f} (ln n)^2      rms resid {math.sqrt(res2[0]/len(nn)):.4f}")
# extrapolation test: fit on 100..500, predict 1000
m = nn <= 500
ce, *_ = np.linalg.lstsq(X[m], y[m], rcond=None); cq, *_ = np.linalg.lstsq(X2[m], y[m], rcond=None)
print(f"    trained on 100..500 -> predict ln R(1000): exp-fit {ce[0]-ce[1]*math.log(1000)-ce[2]*1000:.3f}, "
      f"quasi-poly fit {cq[0]-cq[1]*math.log(1000)**2:.3f}, actual {lr[1000]:.3f}")
print("\n(c) resonance test: residual of local quadratic fit of ln R on [n0-40,n0+40] excluding n0 +-2")
for n0 in [81, 243, 729, 128, 256, 512]:
    xs = [n for n in range(n0-40, n0+41) if abs(n-n0) > 2 and n in lr]
    p = np.polyfit(xs, [lr[n] for n in xs], 2); sd = np.std([lr[n]-np.polyval(p, n) for n in xs])
    print(f"  n0={n0:4d}: resid at n0-1,n0,n0+1 = {[round(lr[n]-np.polyval(p, n), 4) for n in (n0-1, n0, n0+1)]}  "
          f"(spread sd {sd:.4f}); jump ln R(n0)-ln R(n0-1) = {lr[n0]-lr[n0-1]:+.4f}")
d = np.diff([lr[n] for n in N]); print(f"  all one-step increments ln R(n+1)-ln R(n): min {d.min():+.4f} max {d.max():+.4f} "
      f"(argmax n={N[int(np.argmax(d))]}), mean {d.mean():+.5f}")
# periodic structure in increments vs n log2 3 mod 1 (the off oscillation)
fr = np.array([(n*L2) % 1 for n in N[1:]]); print("  corr(increment, frac(n log2 3)) =", round(float(np.corrcoef(d, fr)[0, 1]), 3))
# (d) survival ratio
def survival(J):
    p = {}; cnt = {0: 1}
    for k in range(1, J+1):
        new = {}
        for mm, c in cnt.items():
            for m2 in (mm, mm+1):
                if 3**m2 >= 2**k: new[m2] = new.get(m2, 0) + c
        cnt = new; p[k] = sum(cnt.values()) / 2**k
    return p
p = survival(int(1000*L2) + 3)
print("\n(d) R(n)/p(round(n log2 3))   and   R(n) n^{3/2} 3^{(1-H)n}")
for n in [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]:
    print(f"  n={n:5d}  R/p = {R[n]/p[round(n*L2)]:.4f}    R n^1.5 e^(c n) = {R[n]*n**1.5*math.exp(cinf*n):.4f}   p j^1.5 3^((1-H)n)= {p[round(n*L2)]*n**1.5*math.exp(cinf*n):.4f}")
