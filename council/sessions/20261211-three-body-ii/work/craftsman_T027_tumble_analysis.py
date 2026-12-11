"""CRAFTSMAN T027: digest of the tumbling-law kill test (craftsman_T027_tumble_<pool>.jsonl).
Per family (orbit x principal axis): predicted role (middle -> hyperbolic tumbling pair, extreme -> elliptic) against the measured pair of the
6x6 reduced map; K_meas = s/theta^2 against K_i; theta/L* against b_i*; 4 (T*-T0*)/L*^2 against b_i*.  The comparison uses the smallest
angle computed and, where three angles exist, the Richardson value; an entry is 'converged' if the error decreases with theta."""
import numpy as np, sys, os, json, collections
here = os.path.dirname(os.path.abspath(__file__))
def load(pool): return [json.loads(l) for l in open(os.path.join(here, f'craftsman_T027_tumble_{pool}.jsonl'))]
def tumbling_sigma(ev6, evP):
    """sigma = lam + 1/lam of the tumbling pair, identified by ELIMINATION: of the six values lam+1/lam of the reduced 6x6 map, drop the four
    closest to the values of P_red (theta = 0); what is left is the tumbling pair.  (Taking 'the pair nearest 1' is wrong when P_red itself
    has a multiplier near 1: first-pass artefact on 4 orbits.)"""
    lam = np.array([complex(a, b) for a, b in ev6]); sg = list(lam+1/lam)
    lp = np.array([complex(a, b) for a, b in evP]); sp = sorted(lp+1/lp, key=lambda z: (z.real, z.imag))
    for t in sp:
        k = int(np.argmin([abs(x-t) for x in sg])); sg.pop(k)
    return 0.5*(sg[0]+sg[1]), abs(sg[0]-sg[1])
def digest(pools, verbose=True):
    fams = []; orbits = []; fails = []
    for pool in pools:
        for r in load(pool):
            if 'fail' in r: fails.append((pool, r['key'], r['fail'])); continue
            orbits.append((pool, r))
            for f in r['fam']:
                pts = [p for p in f['pts'] if 'fail' not in p]
                d = dict(pool=pool, key=r['key'], axis=f['axis'], role=f['role'], bstar=f['bstar'], K=f['K'], normal=f['normal'] > 0.5, npts=len(pts),
                         planar_stable=r['planar_stable'], H1=r['H1'], H2=r['H2'], dist1=r['dist1'], rmin=r['rmin'], T=r['T'], Mnorm=r['Mnorm'], m=r['m'])
                if pts:
                    p = pts[-1]; pred = 'H' if f['role'] == 'middle' else 'E'
                    for q in pts:                                   # re-identify the tumbling pair by elimination
                        sg, split = tumbling_sigma(q['ev'], r['evP']); q['typ0'] = q['typ']; q['s0'] = q['s']
                        q['s'] = float(2-sg.real); q['s_over_th2'] = q['s']/q['theta']**2
                        q['typ'] = 'C' if (abs(sg.imag) > 1e-7 or split > 1e-6*max(1, abs(sg))) else ('H' if sg.real > 2 else 'E')
                    d.update(theta=p['theta'], typ=p['typ'], typ0=p['typ0'], match=(p['typ'] == pred), eK=p['s_over_th2']/f['K']-1, eb=p['th_over_L']/f['bstar']-1, eT=4*p['cT']/f['bstar']-1,
                             dother=p['dother'], sK=p['s'], Ls=p['Ls'])
                    if len(pts) >= 2:
                        q = pts[-2]; d.update(eK2=q['s_over_th2']/f['K']-1, eb2=q['th_over_L']/f['bstar']-1, eT2=4*q['cT']/f['bstar']-1)
                    if 'K_ext' in f and len(pts) == 3: d.update(eKx=f['K_ext']/f['K']-1, ebx=f['b_ext']/f['bstar']-1, eTx=4*f['cT_ext']/f['bstar']-1)
                fams.append(d)
    return orbits, fams, fails
if __name__ == '__main__':
    pools = sys.argv[1].split(','); orbits, fams, fails = digest(pools)
    print('pools', pools, ': orbits', len(orbits), ' failed orbits', len(fails), fails[:10])
    meas = [d for d in fams if d['npts'] > 0]; nomeas = [d for d in fams if d['npts'] == 0]
    print('families (orbit x axis):', len(fams), ' measured:', len(meas), ' not converged (Newton):', len(nomeas), [(d['key'], d['axis']) for d in nomeas])
    cnt = collections.Counter((d['role'], d['typ']) for d in meas); print('role x measured type of the tumbling pair:', dict(cnt))
    print('  by position of the axis:', dict(collections.Counter((('normal' if d['normal'] else 'in-plane'), d['role'], d['typ']) for d in meas)))
    print('  by planar stability of the parent:', dict(collections.Counter((('planar-stable' if d['planar_stable'] else 'planar-unstable'), d['role'], d['typ']) for d in meas)))
    mism = [d for d in meas if not d['match']]
    for d in mism: print('  MISMATCH', {k: d[k] for k in ('key', 'axis', 'role', 'typ', 'bstar', 'K', 'theta', 'eK', 'dother', 'dist1', 'H2')})
    # one middle axis per orbit, signs of K
    per = collections.Counter(tuple(sorted(d['role'] for d in fams if d['key'] == r['key'] and d['pool'] == p)) for p, r in orbits); print('roles per orbit:', dict(per))
    for name in ('eK', 'eb', 'eT'):
        e = np.array([abs(d[name]) for d in meas]); ex = np.array([abs(d[name+'x']) for d in meas if name+'x' in d])
        print('  |%s| at the smallest theta: median %.1e, 90%% %.1e, max %.1e (n=%d);   Richardson: median %.1e, 90%% %.1e, max %.1e (n=%d)' % (
            name, np.median(e), np.quantile(e, 0.9), e.max(), len(e), np.median(ex) if len(ex) else np.nan, np.quantile(ex, 0.9) if len(ex) else np.nan, ex.max() if len(ex) else np.nan, len(ex)))
    worst = sorted(meas, key=lambda d: -max(abs(d['eK']), abs(d['eb']), abs(d['eT'])))[:12]
    print('worst 12 (smallest theta):')
    for d in worst:
        print('   %-14s ax%d %-7s %s b*=%+9.4g K=%+10.4g th=%.1e  eK=%+.1e (prev %+.1e) eb=%+.1e (prev %+.1e) eT=%+.1e (prev %+.1e)  H2=%.1e dist1=%.1e |M|=%.0e' % (
            d['key'], d['axis'], d['role'], d['typ'], d['bstar'], d['K'], d['theta'], d['eK'], d.get('eK2', np.nan), d['eb'], d.get('eb2', np.nan), d['eT'], d.get('eT2', np.nan), d['H2'], d['dist1'], d['Mnorm']))
    print('orbit classes:', dict(collections.Counter(r['key'].split(':')[-1].split('_')[0] if p in ('liao_ok', 'uneq', 'liao_all') else p for p, r in orbits)))
    print('middle axis position:', dict(collections.Counter(('normal' if d['normal'] else 'in-plane') for d in fams if d['role'] == 'middle')))
    print('signature of frak B (neg count):', dict(collections.Counter(sum(1 for b in r['bstar'] if b < 0) for p, r in orbits)), ' H2 min %.2e, |H1| min %.2e' % (min(r['H2'] for p, r in orbits), min(abs(r['H1']) for p, r in orbits)))
    print('planar-stable parents:', sum(1 for p, r in orbits if r['planar_stable']), ' asym max %.1e' % max(r['asym'] for p, r in orbits), ' max period shift |tau_b| %.1e' % max(max(abs(t) for t in r['taus']) for p, r in orbits))
