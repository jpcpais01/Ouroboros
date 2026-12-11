"""SKEPTIC T022: is 'stability lives in class I' (C-103, CRAFTSMAN T017/T021) a law or a selection effect?
Reads the CRAFTSMAN's census (craftsman_T013_census_liao*.jsonl) through his own loader; nothing is re-integrated here."""
import numpy as np, json, os, sys, collections
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_census_analysis as CA
from scipy.stats import fisher_exact
good, bad = CA.load('liao')
T8 = CA.T8
def cls(o): return o['cls'].split('.')[0]
def rs(o): return o['rmin']*(o['Ts']/o['T'])**(2/3)
S = [o for o in good if CA.cat3(o) == 'S']
print('robustly stable (TOL 1e-3): %d  by class %s' % (len(S), dict(collections.Counter(o['cls'] for o in S))))
print('%-9s %-5s %9s %8s %9s %5s %10s %10s %9s %8s' % ('key', 'cls', 'T*', 'T*/T8', 'rho', 'Lf', 'a', 'b', 'h', 'sympl'))
for o in sorted(S, key=lambda o: -rs(o)):
    print('%-9s %-5s %9.3f %8.4f %9.2e %5d %10.6f %10.6f %9.2e %8.1e' % (o['key'], o['cls'], o['Ts'], o['Ts']/T8, rs(o), o['Lf'], o['a'][0], o['b'][0], o['h'], o['sympl']))
# ---- 1. is the well-separated stable sample one island?  distance of T*/T8 from an integer, and of T*/Lf from the eight's T8/4
print('\n[1] well separated (rho >= 1e-2):')
W = [o for o in good if rs(o) >= 1e-2]
for c in ('I', 'II'):
    sel = [o for o in W if cls(o) == c]
    print('  class %s: n=%d, median T* %.1f, median Lf %d, median T*/Lf %.3f, median rho %.3f' % (c, len(sel), np.median([o['Ts'] for o in sel]), np.median([o['Lf'] for o in sel]), np.median([o['Ts']/o['Lf'] for o in sel]), np.median([rs(o) for o in sel])))
# ---- 2. the confounder that the CRAFTSMAN's own square law names: the lower index.
print('\n[2] decomposition of the asymmetry on the well-separated sample (indices a,b real unless quadruplet)')
def why(o):
    a = complex(*o['a']); b = complex(*o['b'])
    if abs(a.imag) > 1e-6*max(1, abs(a)): return 'CQ'
    lo = min(a.real, b.real); hi = max(a.real, b.real)
    return ('H' if hi > 2+1e-3 else ('m' if hi > 2-1e-3 else 'e')) + ('I' if lo < -2-1e-3 else ('m' if lo < -2+1e-3 else 'e'))
for c in ('I', 'II'):
    print('  class %s:' % c, dict(collections.Counter(why(o) for o in W if cls(o) == c)))
# how many indices in (-2,2) per orbit (0,1,2) : a null model 'each index is elliptic independently with prob p_c'
for name, sel0 in (('well separated', W), ('all resolved', good)):
    for c in ('I', 'II'):
        sel = [o for o in sel0 if cls(o) == c and why(o) != 'CQ']
        ne = [sum(abs(x) < 2-1e-3 for x in (o['a'][0], o['b'][0])) for o in sel]
        k = collections.Counter(ne); n = len(sel); p = sum(ne)/(2*n)
        print('  %-14s class %-2s n=%3d  #elliptic indices 0/1/2 = %3d/%3d/%3d   p(elliptic index)=%.3f  -> independent-pair expectation of EE: %.1f (observed %d)' % (name, c, n, k[0], k[1], k[2], p, n*p*p, k[2]))
# ---- 3. upper index only (the one the square law does not touch): P(upper index <= 2)
print('\n[3] the upper index alone')
for name, sel0 in (('well separated', W), ('all resolved', good)):
    t = []
    for c in ('I', 'II'):
        sel = [o for o in sel0 if cls(o) == c and why(o) != 'CQ']
        up = sum(max(o['a'][0], o['b'][0]) <= 2+1e-3 for o in sel); t.append([up, len(sel)-up])
    print('  %-14s upper index <= 2: class I %d of %d, class II %d of %d, Fisher p=%.3g' % (name, t[0][0], sum(t[0]), t[1][0], sum(t[1]), fisher_exact(t)[1]))
# ---- 4. class by subclass I.A / I.B and by free-group length, stable fraction among well separated
print('\n[4] stable fraction by word length Lf (all resolved, S only)')
for lo, hi in ((0, 20), (20, 40), (40, 80), (80, 1000)):
    r = []
    for c in ('I', 'II'):
        sel = [o for o in good if cls(o) == c and lo <= o['Lf'] < hi]; r += [sum(CA.cat3(o) == 'S' for o in sel), len(sel)]
    print('  Lf in [%3d,%4d): class I %2d/%3d   class II %2d/%3d' % (lo, hi, *r))
# ---- 5. the three stable class-II orbits and the unresolved ones
print('\n[5] class II stable orbits:')
for o in S:
    if cls(o) == 'II': print('  ', o['key'], 'T*=%.3f rho=%.2e a=%.6f b=%.6f h=%.2e sympl=%.1e clo=%.1e' % (o['Ts'], rs(o), o['a'][0], o['b'][0], o['h'], o['sympl'], o['clo']))
print('unresolved: %d (class I %d, class II %d)' % (len(bad), sum(cls(o) == 'I' for o in bad), sum(cls(o) == 'II' for o in bad)))
# worst case for the 'law': power of the sample. If class II had the same stable rate as class I restricted to NON-satellite orbits

# ======================= second part: proper labels and the 'half-length' null =======================
print('\n[6] proper labels per index (H: >2, E: in (-2,2), I: < -2, m: within 1e-3 of +-2), well separated')
def lab(x): return 'H' if x > 2+1e-3 else ('I' if x < -2-1e-3 else ('E' if abs(x) < 2-1e-3 else 'm'))
def pair(o):
    a = complex(*o['a']); b = complex(*o['b'])
    if abs(a.imag) > 1e-6*max(1, abs(a)): return 'CQ'
    return ''.join(sorted(lab(a.real)+lab(b.real)))
for name, sel0 in (('rho>=1e-2', W), ('rho>=1e-3', [o for o in good if rs(o) >= 1e-3])):
    for c in ('I', 'II'):
        print('  %-10s class %-2s:' % (name, c), dict(sorted(collections.Counter(pair(o) for o in sel0 if cls(o) == c).items())))
print('\n[7] null model "a class-I orbit of length T* is a class-II orbit of length T*/2" (P = Q^2):')
print('    per-index elliptic fraction p_E and median growth rate g = ln|lambda|max / T* (unstable only), by length; rho >= 1e-3')
R = [o for o in good if rs(o) >= 1e-3]
def stats(sel):
    sel2 = [o for o in sel if pair(o) != 'CQ']
    if not sel2: return (0, float('nan'), 0, float('nan'))
    pe = np.mean([abs(x) < 2-1e-3 for o in sel2 for x in (o['a'][0], o['b'][0])])
    nS = sum(CA.cat3(o) == 'S' for o in sel)
    g = [CA.growth(o)/o['Ts'] for o in sel if CA.cat3(o) == 'U']
    return (len(sel), pe, nS, np.median(g) if g else float('nan'))
for lo, hi in ((0, 50), (50, 100), (100, 200), (200, 400), (400, 1e9)):
    s1 = stats([o for o in R if cls(o) == 'I' and lo <= o['Ts'] < hi]); s2 = stats([o for o in R if cls(o) == 'II' and lo <= o['Ts'] < hi])
    s1h = stats([o for o in R if cls(o) == 'I' and 2*lo <= o['Ts'] < 2*hi])
    print('  T* in [%3g,%4g): class II n=%3d p_E=%.3f S=%d g=%.4f | class I same T*: n=%3d p_E=%.3f S=%d g=%.4f | class I at 2T*: n=%3d p_E=%.3f S=%d g=%.4f' % ((lo, hi)+s2+s1+s1h))
# growth per unit time, well separated, unstable orbits
for name, sel0 in (('rho>=1e-2', W), ('rho>=1e-3', R)):
    g1 = [CA.growth(o)/o['Ts'] for o in sel0 if cls(o) == 'I' and CA.cat3(o) == 'U']; g2 = [CA.growth(o)/o['Ts'] for o in sel0 if cls(o) == 'II' and CA.cat3(o) == 'U']
    from scipy.stats import mannwhitneyu
    print('  %-10s growth rate per unit T* of unstable orbits: class I median %.4f (n=%d), class II median %.4f (n=%d), Mann-Whitney p=%.2g' % (name, np.median(g1), len(g1), np.median(g2), len(g2), mannwhitneyu(g1, g2)[1]))
    # the same, but class I measured per HALF period (its Q): growth(Q)/ (T*/2) = growth(P)/T*  -> identical; so the rate is already the fair comparison
# total growth ln|lambda|max: class I at T* vs class II at T*/2
print('\n[8] the lower index: class II has it below -2; what would class II look like if only the upper index counted?')
for name, sel0 in (('rho>=1e-2', W), ('rho>=1e-3', R), ('all', good)):
    r = []
    for c in ('I', 'II'):
        sel = [o for o in sel0 if cls(o) == c and pair(o) != 'CQ']
        r += [sum(max(o['a'][0], o['b'][0]) < 2-1e-3 for o in sel), len(sel)]
    print('  %-10s upper index < 2-1e-3:  class I %3d of %3d (%.2f), class II %3d of %3d (%.2f)   Fisher p=%.3g' % (name, r[0], r[1], r[0]/r[1], r[2], r[3], r[2]/r[3], fisher_exact([[r[0], r[1]-r[0]], [r[2], r[3]-r[2]]])[1]))
