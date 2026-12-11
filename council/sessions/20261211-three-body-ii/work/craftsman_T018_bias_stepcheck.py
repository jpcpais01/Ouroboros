"""CRAFTSMAN T018: answer to SKEPTIC T020 ("the quality gate is not a gate") for the subsample the bias test rests on:
the 94 well-separated Li-Liao orbits (rmin*|E| >= 1e-2).  Recompute (a, b) at step h0 and h0/2 and h0/4 and compare the class S/M/U."""
import numpy as np, sys, os, collections
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T013_census as CE, craftsman_T013_census_analysis as CA
good, bad = CA.load('liao'); rows = {j[0]: j for j in CE.jobs('liao')}
def rs(o): return o['rmin']*(o['Ts']/o['T'])**(2/3)
sel = [o for o in good if rs(o) >= 1e-2]
m = np.ones(3); worst = 0; changed = []; tab = collections.Counter()
for o in sel:
    key, m3, vx, vy, T, meta = rows[o['key']]; x = CE.ic(vx, vy, m3); res = []
    for h in (o['h'], o['h']/2, o['h']/4):
        xe, M, V, quad, info = L3.flowvar(x, m, T, h); a, b = L3.indices(M)
        res.append(dict(a=[a.real, a.imag], b=[b.real, b.imag]))
    c = [CA.cat3(r) for r in res]
    # relative change of the indices between h/2 and h/4
    d = max(abs(complex(*res[1]['a'])-complex(*res[2]['a']))/max(1, abs(complex(*res[2]['a']))), abs(complex(*res[1]['b'])-complex(*res[2]['b']))/max(1, abs(complex(*res[2]['b']))))
    worst = max(worst, d); tab[(o['cls'].split('.')[0], c[2])] += 1
    if len(set(c+[CA.cat3(o)])) > 1: changed.append((o['key'], CA.cat3(o), c))
print('%d well-separated orbits; class at h0, h0/2, h0/4 and in the T017 census identical on %d; changed: %s' % (len(sel), len(sel)-len(changed), changed))
print('max relative change of an index between h0/2 and h0/4: %.1e' % worst)
print('class x stability at h0/4:', dict(sorted(tab.items())))
