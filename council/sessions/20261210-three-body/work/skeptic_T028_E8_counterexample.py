# SKEPTIC T028: test of Conjecture E8 (T021): stutter-free Newton orbits have T*/n_s <= T*_8/6, equality only for the eight.
# Data: Hristov-Hristova Euler set (raw syzygy strings, /tmp/sofia), Hristov et al. 821 satellites and 462 choreographies
# (data/sofia_*.csv, T* to 30+ digits; n_s, n_raw, closure, choreography residual from craftsman_T018_choreo_*.json).
import csv, json
from mpmath import mp, mpf
mp.dps = 40
T8 = mpf('9.2376812507245496961702104423909'); e8 = T8/6
for js, cs in [('data/craftsman_T018_choreo_sat.json', 'data/sofia_sat821.csv'), ('data/craftsman_T018_choreo_chor.json', 'data/sofia_chor462.csv')]:
    d = json.load(open(js)); rows = list(csv.DictReader(open(cs)))
    above = [(r['N'], r['k'], x['n_s'], x['n_raw'], x['fix_err'], x['choreo_res'], mp.nstr(mpf(r['Tstar']), 18),
              mp.nstr(mpf(r['Tstar'])/x['n_s']/e8-1, 4)) for x, r in zip(d, rows)
             if x.get('n_s') and mpf(r['Tstar'])/x['n_s'] > e8*(1+mpf('1e-20'))]
    print(cs, ': orbits with T*/n_s above the eight (N,k,n_s,n_raw,closure,choreo_res,T*,rel excess):')
    for a in above: print('   ', a)
D = '/tmp/sofia'
nums = [l.split() for l in open(D+'/e_100_12431.txt') if l.strip()]
syz = [l.split() for l in open(D+'/e_syz_12431.txt') if l.strip()]
out = {}
for (vx, vy, T, Ts), (st, cnt) in zip(nums, syz):
    raw = list(st)
    if not (raw[0] == raw[-1] and len(raw)-1 == int(cnt)): continue
    raw = raw[:-1]; n = len(raw)
    if any(raw[i] == raw[(i+1) % n] for i in range(n)): continue
    allpass = all(raw[(i-1) % n] != raw[(i+1) % n] for i in range(n))
    out[Ts[:25]] = (mpf(Ts), n, allpass, ''.join(raw))
L = sorted(out.values(), key=lambda r: -r[0]/r[1])
print('Euler set, stutter-free distinct:', len(L))
print('  above the eight:', [(mp.nstr(r[0], 18), r[1], r[3], mp.nstr(r[0]/r[1]/e8-1, 4)) for r in L if r[0]/r[1] > e8*(1+mpf('1e-20'))])
print('  largest T*/n_s among orbits with >= 1 turn (not all-pass):')
for r in [r for r in L if not r[2]][:3]: print('    ', mp.nstr(r[0], 10), r[1], mp.nstr(r[0]/r[1]/e8-1, 5), r[3][:44])
