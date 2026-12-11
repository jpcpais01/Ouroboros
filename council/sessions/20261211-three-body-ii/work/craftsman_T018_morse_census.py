"""CRAFTSMAN T018: Morse index + chi* + (a,b) for catalogue orbits (all L = 0), to test Law K (ii)/(K3) of T015:
      sign (2-a)(2-b)  =?  - (-1)^ind * sign chi*.
Each orbit from NB = 3 base points (index, chi*, a, b must agree).  Usage: python3 craftsman_T018_morse_census.py <sat|chor|liao> [NP]"""
import numpy as np, sys, os, json, signal, time
from multiprocessing import Pool
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T018_morse as MO, craftsman_T013_census as CE, craftsman_T013_census_analysis as CA
class _TO(BaseException): pass
def work(job):
    key, m3, vx, vy, T, h, meta = job
    def _alarm(*a): raise _TO('timeout')
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(240); t0 = time.time()
    m = np.array([1., 1., m3]); x = CE.ic(vx, vy, m3)
    try:
        res = []
        for k in range(3):
            tb = T*k/3*0.61803
            xb = x if k == 0 else L3.flowvar(x, m, tb, h)[0]
            r = MO.morse_from(xb, m, T, h)
            a, b = L3.indices(r['M']); chi, cres = MO.chi_star(xb, m, r['M'])
            res.append(dict(nconj=r['nconj'], q=[float(u) for u in r['q']], negQ=r['negQ'], ind=r['ind'], condB=float(r['condB']), asym=float(r['asym']),
                            leak=float(r['zero_leak']), svmin=float(r['svmin']), a=[a.real, a.imag], b=[b.real, b.imag], chi=float(chi), chires=float(cres),
                            clo=float(np.linalg.norm(r['xe']-xb))))
        out = dict(key=key, T=T, h=h, base=res, sec=time.time()-t0, **meta)
    except (Exception, _TO) as e:
        out = dict(key=key, error=str(e), **meta)
    signal.alarm(0); return out
if __name__ == '__main__':
    which = sys.argv[1]; NP = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    good, bad = CA.load(which)
    cen = {o['key']: o for o in good}
    J = []
    for j in CE.jobs(which):
        key, m3, vx, vy, T, meta = j
        if key not in cen: continue
        o = cen[key]

        J.append((key, m3, vx, vy, T, o['h'], dict(cat=which, type=o['type'], cat3=CA.cat3(o), lam_max=o['lam_max'], rmin=o['rmin'], Ts=o['Ts'], cls=meta.get('cls', ''), **{k: meta[k] for k in ('N', 'k', 'choreo', 'stable_cat') if k in meta})))
    # stable first, then by period
    J.sort(key=lambda j: (j[6]['cat3'] != 'S', j[4]/j[5]))
    fn = os.path.join(here, f'craftsman_T018_morse_{which}.jsonl')
    done = set(json.loads(l)['key'] for l in open(fn)) if os.path.exists(fn) else set()
    J = [j for j in J if j[0] not in done]
    print(len(J), 'jobs', flush=True)
    with Pool(NP) as p, open(fn, 'a') as f:
        for o in p.imap_unordered(work, J, chunksize=1):
            f.write(json.dumps(o)+'\n'); f.flush()
    print('done', which)
