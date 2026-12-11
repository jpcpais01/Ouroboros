"""CRAFTSMAN T027: run craftsman_T027_tumble.test on a pool of catalogue orbits (all L = 0, Euler-configuration initial conditions).
usage: python3 craftsman_T027_tumble_census.py <pool> <nproc>     pool in {liao_ok, liao_all, uneq, sep, chor, sat}
Output: craftsman_T027_tumble_<pool>.jsonl (one line per orbit; resumable)."""
import numpy as np, sys, os, csv, json, signal
from multiprocessing import Pool
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_lib3 as L, craftsman_T027_tumble as TT
D = os.path.join(here, '../../20261210-three-body/work/data/')
class _TO(BaseException): pass
def jobs(pool):
    J = []
    if pool in ('liao_ok', 'liao_all'):
        okset = {(r['cls'], r['n']) for r in json.load(open(os.path.join(here, 'heretic_T016_census.json'))) if r.get('ok')}
        for r in csv.DictReader(open(D+'liao2017_equal_mass.csv')):
            if pool == 'liao_all' or (r['cls'], r['n']) in okset:
                J.append((f"{r['cls']}_{r['n']}", 1.0, float(r['v1']), float(r['v2']), float(r['T'])))
    elif pool == 'uneq':
        rows = list(csv.DictReader(open(D+'liao2018_unequal_mass.csv')))
        rows = [r for r in rows if float(r['T']) < 60]
        rng = np.random.default_rng(27); idx = rng.permutation(len(rows))[:int(os.environ.get('NUNEQ', 80))]
        for k in sorted(idx):
            r = rows[k]; J.append((f"U{r['m3']}:{r['cls']}_{r['n']}", float(r['m3']), float(r['v1']), float(r['v2']), float(r['T'])))
    elif pool == 'sep':                       # well separated (rmin >= 0.03, T <= 80 in the T013 census): Li-Liao equal + unequal
        for cat in ('liao', 'uneq'):
            for l in open(os.path.join(here, f'craftsman_T013_census_{cat}.jsonl')):
                r = json.loads(l)
                if r.get('rmin') and r['rmin'] >= 0.03 and r['T'] <= 80:
                    if cat == 'liao':
                        row = next(x for x in csv.DictReader(open(D+'liao2017_equal_mass.csv')) if f"{x['cls']}_{x['n']}" == r['key'])
                        J.append((r['key'], 1.0, float(row['v1']), float(row['v2']), float(row['T'])))
                    else:
                        k, m3 = r['key'].split('|m3='); row = next(x for x in csv.DictReader(open(D+'liao2018_unequal_mass.csv')) if f"{x['cls']}_{x['n']}" == k and x['m3'] == m3)
                        J.append((f"U{m3}:{k}", float(m3), float(row['v1']), float(row['v2']), float(row['T'])))
    else:
        f = 'sofia_chor462.csv' if pool == 'chor' else 'sofia_sat821.csv'
        rows = [r for r in csv.DictReader(open(D+f)) if float(r['T']) < 80][:int(os.environ.get('NSOF', 40))]
        for r in rows: J.append((f"{pool}{r['N']}", 1.0, float(r['vx']), float(r['vy']), float(r['T'])))
    return sorted(J, key=lambda j: j[4])
def work(job):
    key, m3, vx, vy, T = job
    def _alarm(*a): raise _TO()
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(int(os.environ.get('ALARM', 240)))
    try:
        o = TT.test(key, L.euler_ic(vx, vy, m3), T, np.array([1.0, 1.0, m3]))
    except _TO: o = dict(key=key, fail='timeout')
    except Exception as e: o = dict(key=key, fail=repr(e))
    signal.alarm(0); return o
if __name__ == '__main__':
    pool = sys.argv[1]; nproc = int(sys.argv[2]); fn = os.path.join(here, f'craftsman_T027_tumble_{pool}.jsonl')
    done = set()
    if os.path.exists(fn): done = {json.loads(l)['key'] for l in open(fn)}
    J = [j for j in jobs(pool) if j[0] not in done]; print(len(J), 'jobs', flush=True)
    with Pool(nproc) as p, open(fn, 'a') as f:
        for o in p.imap_unordered(work, J):
            f.write(json.dumps(o, default=float)+'\n'); f.flush()
            print(o['key'], 'FAIL '+o['fail'] if 'fail' in o else 'ok %.1fs' % o['time'], flush=True)
