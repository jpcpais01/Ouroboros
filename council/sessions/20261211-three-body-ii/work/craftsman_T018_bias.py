"""CRAFTSMAN T018: is 'stability lives in class I' (Li-Liao 695, T017 census) an artefact of near-collision bias?
Uses craftsman_T013_census_liao(.jsonl, _redo.jsonl).  rmin = closest approach over the period (units of the catalogue: E ~ -0.5..-2)."""
import numpy as np, json, os, sys, collections
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_census_analysis as CA
from scipy.stats import fisher_exact
good, bad = CA.load('liao')
allrows = good+bad
def cls(o): return o['cls'].split('.')[0]
print('Li-Liao 695: resolved %d, unresolved %d' % (len(good), len(bad)))
print('unresolved by class:', dict(collections.Counter(cls(o) for o in bad)), ' resolved by class:', dict(collections.Counter(cls(o) for o in good)))
rm_bad = [o.get('rmin', np.nan) for o in bad]
print('rmin of unresolved (where the first pass recorded one): n=%d median %.1e max %.1e' % (np.sum(np.isfinite(rm_bad)), np.nanmedian(rm_bad), np.nanmax(rm_bad)))
# scale-free closest approach: rmin * |E| (E from T* = T |E|^{3/2})
def rs(o): return o['rmin']*(o['Ts']/o['T'])**(2/3)
print('\nstable fraction by closest approach (resolved orbits only);  S robustly stable, M marginal, U unstable')
edges = [0, 1e-4, 1e-3, 1e-2, 3e-2, 1e-1, 10]
print('  %-22s | %-28s | %-28s' % ('rmin*|E| in', 'class I   n   S   M   U', 'class II  n   S   M   U'))
tab = {}
for lo, hi in zip(edges[:-1], edges[1:]):
    row = []
    for c in ('I', 'II'):
        sel = [o for o in good if cls(o) == c and lo <= rs(o) < hi]; k = collections.Counter(CA.cat3(o) for o in sel)
        row.append((len(sel), k['S'], k['M'], k['U'])); tab[(lo, hi, c)] = row[-1]
    print('  [%7.0e, %7.0e)    |          %4d %3d %3d %3d   |          %4d %3d %3d %3d' % ((lo, hi)+row[0]+row[1]))
for thr in (1e-2, 3e-2):
    A = [o for o in good if rs(o) >= thr]
    t = [[sum(CA.cat3(o) == 'S' for o in A if cls(o) == c), sum(CA.cat3(o) != 'S' for o in A if cls(o) == c)] for c in ('I', 'II')]
    print('well-separated orbits (rmin*|E| >= %g): class I %d S of %d; class II %d S of %d; Fisher exact two-sided p = %.3g' % (thr, t[0][0], sum(t[0]), t[1][0], sum(t[1]), fisher_exact(t)[1]))
    t = [[sum(CA.cat3(o) != 'U' for o in A if cls(o) == c), sum(CA.cat3(o) == 'U' for o in A if cls(o) == c)] for c in ('I', 'II')]
    print('      same with S+M (not unstable): class I %d of %d; class II %d of %d; p = %.3g' % (t[0][0], sum(t[0]), t[1][0], sum(t[1]), fisher_exact(t)[1]))
# period matching
print('\nby period (resolved): T* bins')
for lo, hi in ((0, 100), (100, 200), (200, 400), (400, 1e9)):
    row = []
    for c in ('I', 'II'):
        sel = [o for o in good if cls(o) == c and lo <= o['Ts'] < hi]; k = collections.Counter(CA.cat3(o) for o in sel); row += [len(sel), k['S'], k['M'], k['U']]
    print('  T* in [%4g, %4g):  class I n=%3d S=%2d M=%3d U=%3d | class II n=%3d S=%2d M=%3d U=%3d' % tuple([lo, hi]+row))
# what makes class II unstable: which index leaves [-2,2]
def why(o):
    a = complex(*o['a']); b = complex(*o['b'])
    if abs(a.imag) > 1e-6*max(1, abs(a)): return 'complex quadruplet'
    lo = min(a.real, b.real); hi = max(a.real, b.real)
    return ('hyp(>2)' if hi > 2+1e-3 else 'ok') + ' / ' + ('inv-hyp(<-2)' if lo < -2-1e-3 else 'ok')
for c in ('I', 'II'):
    print('class', c, 'unstable+marginal orbits by mechanism (upper index / lower index):', dict(collections.Counter(why(o) for o in good if cls(o) == c and CA.cat3(o) != 'S')))
# class II orbits whose only instability is the lower index < -2 (the route the square law forbids in class I)
onlylow = [o for o in good if cls(o) == 'II' and why(o) == 'ok / inv-hyp(<-2)']
print('class II orbits unstable ONLY through an index < -2 (forbidden in class I by the square law): %d of %d resolved class II' % (len(onlylow), sum(cls(o) == 'II' for o in good)))
