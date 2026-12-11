"""CRAFTSMAN T018: combined table for the Law K sign test over the three catalogues (deduplicated by T* to 9 decimals across catalogues)."""
import numpy as np, sys, os, collections
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T018_morse_analysis as AN
allD = {}; tot = collections.Counter()
for cat in ('liao', 'sat', 'chor'):
    R = AN.load(cat); tot[cat] = len(R)
    for o in R:
        d = AN.digest(o)
        if d: d['cat'] = cat; allD.setdefault(round(d['Ts'], 9), d)
U = list(allD.values()); G = [d for d in U if d['ok']]
print('orbits processed:', dict(tot), ' distinct:', len(U), ' pass all gates:', len(G))
print('gate failures: index/base-point/Dirichlet/|q|<1e-4: %d; chi* unreliable: %d; eps unreliable or marginal: %d' % (sum(not d['ok_ind'] for d in U), sum(not d['ok_chi'] for d in U), sum(not d['ok_ab'] for d in U)))
law = [d['eps'] == -(-1)**d['ind']*int(np.sign(d['chi'])) for d in G]
print('LAW K (sign form):  sign (2-a)(2-b) = -(-1)^ind sign chi*   holds on %d of %d' % (sum(law), len(G)))
print('\n   (index parity, sign chi*)   ->  eps=+1   eps=-1        [Law K allows only:  (even,-)->+1, (odd,+)->+1, (even,+)->-1, (odd,-)->-1]')
for par in (0, 1):
    for sc in (-1, 1):
        sel = [d for d in G if d['ind'] % 2 == par and np.sign(d['chi']) == sc]
        print('   (%s, %s)                 %5d     %5d' % ('even' if par == 0 else 'odd ', '-' if sc < 0 else '+', sum(d['eps'] == 1 for d in sel), sum(d['eps'] == -1 for d in sel)))
print('\nK3 on the robustly stable orbits (S), by catalogue:  (even index, chi*<0) / (odd index, chi*>0) / forbidden')
for cat in ('liao', 'sat', 'chor'):
    S = [d for d in G if d['cat'] == cat and d['cat3'] == 'S']
    e = sum(d['ind'] % 2 == 0 and d['chi'] < 0 for d in S); o = sum(d['ind'] % 2 == 1 and d['chi'] > 0 for d in S)
    print('   %-5s n=%3d:   %3d / %3d / %d' % (cat, len(S), e, o, len(S)-e-o))
S = [d for d in G if d['cat3'] == 'S']
print('   stable orbits with chi* > 0 (co-rotating; all have odd index):', [(d['key'], d['ind'], round(d['chi'], 1)) for d in S if d['chi'] > 0])
print('   elliptic-elliptic but index parity odd would need chi*>0: stable total %d, of which chi*<0: %d' % (len(S), sum(d['chi'] < 0 for d in S)))

# satellites of the eight: index against the index of the k-th iterate, ind(8^k) = 4k + 2 floor(k a1) + 2 floor(k a2)
a1 = -0.008422725; a2 = 0.298092529
f = lambda k: 4*k+2*int(np.floor(k*a1))+2*int(np.floor(k*a2))
sat = [d for d in G if d['cat'] in ('sat', 'chor') and d.get('k')]
print('\nSofia orbits (period ~ k eights): defect  ind(8^k) - ind(orbit),  by stability')
for c3 in ('S', 'U'):
    dd = collections.Counter(f(d['k'])-d['ind'] for d in sat if d['cat3'] == c3)
    print('   %s n=%3d:' % (c3, sum(dd.values())), dict(sorted(dd.items())))
par = collections.Counter(((f(d['k'])-d['ind']) % 2, d['cat3']) for d in sat)
print('   parity of the defect x stability:', dict(sorted(par.items())))
print('   chi*/k for stable Sofia orbits: median %.2f, quartiles %s   (eight: -14.364)' % (np.median([d['chi']/d['k'] for d in sat if d['cat3'] == 'S']), np.round(np.percentile([d['chi']/d['k'] for d in sat if d['cat3'] == 'S'], [25, 75]), 2)))
