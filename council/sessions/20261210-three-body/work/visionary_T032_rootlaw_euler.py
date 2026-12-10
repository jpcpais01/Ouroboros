# VISIONARY T032 (b): Newtonian test of the |H|-th root law on the Hristov-Hristova Euler set (complete search
# of the Euler slice for T* < 70; 12,431 i.c. for 6,333 orbits).  Orbits met once in the slice (type I, an extra
# half-period symmetry: |Sym| = 4) vs met twice (type II, reversor only: |Sym| = 2).  Root law predicts
# log N_I(X) / log N_II(X) -> (1/4)/(1/2) = 1/2, i.e. growth rates in X with ratio 1/2.
import numpy as np, collections, sys
D = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sofia'
nums = [l.split() for l in open(D + '/e_100_12431.txt') if l.strip()]
mult = collections.Counter(round(float(Ts), 6) for (vx, vy, T, Ts) in nums)
TI = np.sort([t for t, m in mult.items() if m == 1]); TII = np.sort([t for t, m in mult.items() if m == 2])
print(f"orbits: {len(mult)}; met once (type I) {len(TI)}; twice (type II) {len(TII)}; other multiplicities {sum(1 for m in mult.values() if m > 2)}")
for X in (20, 30, 40, 50, 60, 70):
    nI, nII = np.sum(TI < X), np.sum(TII < X)
    print(f"  T* < {X}: N_I = {nI:4d}  N_II = {nII:5d}   log N_I / log N_II = {np.log(max(nI,1))/np.log(max(nII,2)):.3f}")
def rate(T, lo, hi):
    xs = np.arange(lo, hi + 1, 2.0); ys = np.log([max(np.sum(T < x), 1) for x in xs])
    return np.polyfit(xs, ys, 1)[0]
for lo, hi in ((30, 50), (40, 60), (50, 70)):
    rI, rII = rate(TI, lo, hi), rate(TII, lo, hi)
    print(f"  growth rate d log N / dX on [{lo},{hi}]: type I {rI:.4f}, type II {rII:.4f}, ratio {rI/rII:.3f}")
