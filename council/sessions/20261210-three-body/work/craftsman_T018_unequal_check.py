# CRAFTSMAN T018: check the word -> syzygy convention on the unequal-mass catalogue by direct integration
# (half period + reversor, as craftsman_T018_syzygy_times.run), and recompute T* = T|E|^{3/2} from the i.c.
import csv, sys, json, numpy as np
from multiprocessing import Pool
W = __file__.rsplit('/', 1)[0]; sys.path.insert(0, W)
import io, contextlib
from craftsman_T018_syzygy_times import run
with contextlib.redirect_stdout(io.StringIO()):
    from craftsman_T018_analyze_times import reduce_with_times, canon
from heretic_T0xx_syzygy import syz as word2syz
rows = list(csv.DictReader(open(W + '/data/liao2018_unequal_mass.csv')))
if __name__ == '__main__':
    nper = int(sys.argv[1]) if len(sys.argv) > 1 else 25
    sel = []
    for m3 in ['0.5', '0.75', '2', '4', '5', '8', '10']:
        rs = sorted([r for r in rows if r['m3'] == m3], key=lambda r: float(r['T']))
        sel += rs[:: max(1, len(rs)//nper)][:nper]
    jobs = [(r['cls']+'_'+r['n']+'_'+r['m3'], float(r['v1']), float(r['v2']), float(r['T']), float(r['m3'])) for r in sel]
    with Pool(4) as p: out = p.map(run, jobs, chunksize=1)
    json.dump(out, open(W + '/data/craftsman_T018_unequal_syz.json', 'w'))
    from collections import defaultdict
    stat = defaultdict(lambda: [0, 0, 0, 0])
    for r, o in zip(sel, out):
        st = stat[r['m3']]; st[0] += 1
        Ts = o['T']*abs(o['E'])**1.5
        if abs(Ts - float(r['Tstar'])) > 2e-3*max(1, Ts): print('T* mismatch', o['key'], Ts, r['Tstar'])
        if o['fix_err'] > 1e-4: st[1] += 1; continue
        ev = reduce_with_times(o['times'], o['mids'], o['T']); s = [m for t, m in ev]
        w = word2syz(r['word'], 'P')
        if canon(s) == canon(w): st[2] += 1
        else:
            st[3] += 1
            if st[3] <= 3: print('MISMATCH', o['key'], 'n_int', len(s), 'n_word', len(w), ''.join(map(str, s))[:60], '|', ''.join(map(str, w))[:60])
    for m3, st in stat.items(): print(f'm3={m3}: sampled {st[0]}, bad closure {st[1]}, word image matches integration {st[2]}, mismatches {st[3]}')
