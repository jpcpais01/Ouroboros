# CRAFTSMAN T040: kill tests of the Visionary's root law (T032), on data from single searches.
# (a) free-fall set (Hristov-Hristova-Dmitrasinovic-Tanikawa 2308.16159): 24,582 i.c.s, 236 self-dual (|Sym|=4)
#     vs the rest (|Sym|=2, each orbit met twice).  Root law: rate ratio 1/2.
# (b) choreographies: chor462 / nontriv164 completeness in T*, and the Euler set (T*<70) choreographies.
import numpy as np, csv, sys
W = __file__.rsplit('/', 1)[0]
FF = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ffall'
S = np.array([[float(x) for x in l.split()[:4]] for l in open(FF + '/sol_80.txt')])
D = np.array([[float(x) for x in l.split()[:4]] for l in open(FF + '/sd_80.txt')])
isd = np.zeros(len(S), bool)
for d in D: isd[np.argmin(np.abs(S[:, 0]-d[0]) + np.abs(S[:, 1]-d[1]))] = True
Tsd, Trest = np.sort(S[isd, 3]), np.sort(S[~isd, 3])
print(f"free-fall: {len(S)} i.c.s; self-dual {isd.sum()}; rest {len(Trest)} (= {len(Trest)/2:.0f} orbits x 2)")
def rate(T, lo, hi, step=1.0):
    xs = np.arange(lo, hi + 1e-9, step); ys = np.log([max(np.sum(T < x), 1) for x in xs])
    p, cov = np.polyfit(xs, ys, 1, cov=True); return p[0], np.sqrt(cov[0, 0])
print(" N(T*<X):", [(X, int((Tsd < X).sum()), int((Trest < X).sum())) for X in (20, 30, 40, 50, 60, 70, 80)])
for lo, hi in ((20, 40), (30, 50), (40, 60), (50, 70), (60, 80), (30, 80)):
    a, ea = rate(Tsd, lo, hi); b, eb = rate(Trest, lo, hi)
    print(f"  [{lo},{hi}]  self-dual {a:.4f}+-{ea:.4f}  rest {b:.4f}+-{eb:.4f}  ratio {a/b:.3f}")
print("  log N_sd / log N_rest at X=50,60,70,80:",
      [round(np.log((Tsd < X).sum())/np.log((Trest < X).sum()/2), 3) for X in (50, 60, 70, 80)])
# (b)
C = np.sort([float(r['Tstar']) for r in csv.DictReader(open(W + '/data/sofia_chor462.csv'))])
print("\nchor462 N(T*<X):", [(X, int((C < X).sum())) for X in (50, 70, 100, 200, 400, 800, 1700)])
xs = np.array([100, 200, 400, 800]); ys = np.array([(C < x).sum() for x in xs])
print("  local exponent of N ~ X^a, doublings 100->200->400->800:", np.round(np.diff(np.log(ys))/np.log(2), 2))
for lo, hi in ((100, 400), (400, 800), (800, 1300)):
    a, ea = rate(C, lo, hi, 10.0); print(f"  chor462 d log N/dT* on [{lo},{hi}]: {a:.4f}+-{ea:.4f}")
E = np.array([[float(x) for x in l.split()[:4]] for l in open('/tmp/sofia/e_100_12431.txt')])
Ts = np.unique(np.round(E[:, 3], 6))
ch = [c for c in C if c < 75]
print(f"Euler set (complete T*<70): {len(Ts)} orbits, of which dynamical choreographies (in chor462): {len(ch)}: {np.round(ch, 3)}")
for X in (50, 60, 70):
    nc = sum(c < X for c in ch); nII = sum(1 for t in Ts if t < X)
    print(f"  X={X}: N_chor={nc}, N_all={nII}, log N_chor/log N_all = {np.log(max(nc,1))/np.log(nII):.3f}")
# (c) the root exponent directly: beta = d log N_small / d log N_big  (root law: 1/2 for both tests), sliding windows
def beta(Ta, Tb, lo, hi, step=1.0):
    xs = np.arange(lo, hi + 1e-9, step)
    a = np.log([max((Ta < x).sum(), 1) for x in xs]); b = np.log([max((Tb < x).sum(), 1) for x in xs])
    return np.polyfit(b, a, 1)[0]
import collections
mult = collections.Counter(round(float(l.split()[3]), 6) for l in open('/tmp/sofia/e_100_12431.txt'))
TI = np.sort([t for t, m in mult.items() if m == 1]); TII = np.sort([t for t, m in mult.items() if m == 2])
print("\nroot exponent beta = dlogN_small/dlogN_big in sliding windows (prediction 0.5):")
print("  window    free-fall sd/rest   Euler I/II")
for lo in (30, 35, 40, 45, 50, 55, 60):
    hi = lo + 20
    print(f"  [{lo},{hi}]   {beta(Tsd, Trest, lo, min(hi, 80)):.3f}             {beta(TI, TII, lo, min(hi, 70)) if lo + 5 < 70 else float('nan'):.3f}")
# (d) prefactor test (Skeptic T041: types with the same exponent can differ by powers of X):
#     if N_sd ~ X^a * N_rest^(1/2), then log N_sd - 0.5 log N_rest is linear in log X with slope a.
print("\nprefactor test: y = log N_small - 0.5 log N_big vs log X")
for lab, Ta, Tb, xs in (("free-fall sd/rest", Tsd, Trest, np.arange(30, 81, 2.0)), ("Euler I/II", TI, TII, np.arange(30, 71, 2.0))):
    y = np.array([np.log((Ta < x).sum()) - 0.5*np.log((Tb < x).sum()) for x in xs])
    p = np.polyfit(np.log(xs), y, 1); r = y - np.polyval(p, np.log(xs))
    p2 = np.polyfit(np.log(xs), y, 2)
    print(f"  {lab}: slope a = {p[0]:.2f}, rms residual {np.sqrt((r**2).mean()):.3f};  local slopes (quadratic fit) at X=35,50,65: " +
          ", ".join(f"{np.polyval(np.polyder(p2), np.log(X)):.2f}" for X in (35, 50, 65)))
# (b2) added at the T046 stand-behind round: the Euler-set choreography count quoted in T042 (4, 6, 10 at X = 50, 60, 70)
#      was not printed by section (b), which used chor462 only and counted its duplicate entries.  Here: catalogue
#      choreographies (chor462 u nontriv164, unique T* to 1e-4) that are met in the Euler set (|dT*| < 1e-4).
NT = np.array([float(l.split()[3]) for l in open(FF + '/nontriv_180.txt')])
CH = np.unique(np.round(np.concatenate([C, NT]), 4))
EU = np.unique(np.round(E[:, 3], 4))
met = np.array([c for c in CH if c < 70 and np.min(np.abs(EU - c)) < 1e-4])
print("\nEuler-set choreographies (chor462 u nontriv164, unique, met in the Euler set), T* < 70:", met)
Nc = {X: int((met < X).sum()) for X in (50, 60, 70)}
print("  N_chor(T*<X) at X=50,60,70:", Nc)
print(f"  crude rates: log(N70/N50)/20 = {np.log(Nc[70]/Nc[50])/20:.4f}, log(N70/N60)/10 = {np.log(Nc[70]/Nc[60])/10:.4f}")
