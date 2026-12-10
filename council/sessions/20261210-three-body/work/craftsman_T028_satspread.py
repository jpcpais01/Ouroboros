# CRAFTSMAN T028: Scholar T028 conjecture -- within the eight-satellite classes nu_8^k the spread of T* grows at most
# linearly in k, so T*/(k T*_8) - 1 stays O(1e-7).  Data: Hristov et al. 821 satellites + 462 trivial choreographies
# (all in classes nu_8^k: n_s = 6k, all-pass, checked in T018), 30-digit catalogue T*.
import csv, collections
from mpmath import mp, mpf
mp.dps = 40
T8 = mpf('9.2376812507245496961702104423909692174138850395881431264638892770908713')
W = __file__.rsplit('/', 1)[0]
by = collections.defaultdict(list)
for f in ('sofia_sat821.csv', 'sofia_chor462.csv'):
    for r in csv.DictReader(open(f"{W}/data/{f}")):
        by[int(r['k'])].append((float(mpf(r['Tstar'])/(int(r['k'])*T8) - 1), f[6:9], r['N']))
print(" k   N   min rel     max rel     spread*k*T8 (absolute T* spread)")
ex = []
for k in sorted(by):
    v = sorted(set(x[0] for x in by[k]))
    ex.append((max(v), k))
    if len(v) >= 2 or max(v) > 0: print(f"{k:4d} {len(v):3d}  {v[0]:+.3e}  {v[-1]:+.3e}   {(v[-1]-v[0])*k*float(T8):.3e}")
print("largest excess over the eight line by k:", sorted(ex, reverse=True)[:6])
