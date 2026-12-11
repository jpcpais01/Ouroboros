"""CRAFTSMAN T012 (b4): syzygy gaps on session I's catalogues.  For every orbit: integrate one period, list the syzygies,
gap* = gap |E|^{3/2}.  All these catalogues start at a collinear configuration (syzygy at t=0=T).
Output: craftsman_T012_catalogue_<name>.csv with key, T*, n_raw, max gap*, min gap*, T*/n_raw, closure, rmin."""
import numpy as np, csv, sys, time
from craftsman_T012_lib import *
D = '../../20261210-three-body/work/data/'
def run(name, rows, hstep=0.01):
    out = []; t0 = time.time()
    for key, x0, m, T in rows:
        E = energy(x0, m)[0]; s = abs(E)**1.5
        tz, xe, rm = scan(x0, m, T, hstep, nmax=400000)
        clo = np.abs(xe-x0).max()
        guard = max(1e-7*T, min(0.02/s, 200*clo/s))      # the syzygy at t=T is found at T +- O(closure): do not count it twice
        inner = tz[(tz > 1e-9) & (tz < T-guard)]
        ts = np.concatenate([[0.0], inner, [T]]); gaps = np.diff(ts)*s
        out.append((key, T*s, len(gaps), gaps.max(), gaps.min(), T*s/len(gaps), clo, rm, sum(m[0]*m[1:])+m[1]*m[2], sum(m)))
    with open(f'craftsman_T012_catalogue_{name}.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['key', 'Tstar', 'n_raw', 'maxgap', 'mingap', 'Tstar_per_nraw', 'closure', 'rmin', 'sigma2', 'M'])
        for r in out: w.writerow([r[0]]+[f'{v:.10g}' for v in r[1:]])
    A = np.array([r[1:] for r in out], float); good = A[:, 5] < 1e-3
    print(f"== {name}: {len(out)} orbits in {time.time()-t0:.0f}s; closure < 1e-3 for {good.sum()} (median closure {np.median(A[:,5]):.1e})")
    i = np.argmax(A[:, 2]); print(f"   largest single gap*: {A[i,2]:.5f} on {out[i][0]} (T*={A[i,0]:.4f}, n_raw={int(A[i,1])}, closure {A[i,5]:.1e});  top 5: " + ", ".join(f"{out[j][0]}:{A[j,2]:.4f}" for j in np.argsort(-A[:, 2])[:5]))
    if good.any():
        G = np.where(good)[0]; j = G[np.argmax(A[G, 4])]; k = G[np.argmin(A[G, 4])]
        print(f"   T*/n_raw over closed orbits: max {A[j,4]:.6f} on {out[j][0]}, min {A[k,4]:.6f} on {out[k][0]} (n_raw={int(A[k,1])})")
        print(f"   n_raw odd on {(A[G,1]%2==1).sum()} closed orbits;  smallest single gap* {A[G,3].min():.3e}")
    return out, A
if __name__ == "__main__":
    which = sys.argv[1]
    if which == 'liao':
        rows = []
        for r in csv.DictReader(open(D+'liao2017_equal_mass.csv')):
            rows.append((f"{r['cls']}_{r['n']}", suvakov_ic(float(r['v1']), float(r['v2'])), np.ones(3), float(r['T'])))
        run('liao2017', rows)
    elif which in ('sat', 'chor'):
        fn = {'sat': 'sofia_sat821.csv', 'chor': 'sofia_chor462.csv'}[which]; rows = []
        for r in csv.DictReader(open(D+fn)):
            rows.append((f"{which}{r['N']}|k={r['k']}|st={r['stable']}|ch={r['choreo']}", suvakov_ic(float(r['vx']), float(r['vy'])), np.ones(3), float(r['T'])))
        run('sofia_'+which, rows)
    elif which == 'unequal':
        rows = []
        for r in csv.DictReader(open(D+'liao2018_unequal_mass.csv')):
            m3 = float(r['m3']); rows.append((f"{r['cls']}_{r['n']}|m3={r['m3']}", liao_unequal_ic(float(r['v1']), float(r['v2']), m3), np.array([1, 1, m3]), float(r['T'])))
        out, A = run('liao2018_unequal', rows)
        for m3 in sorted(set(float(r[0].split('m3=')[1]) for r in out)):
            idx = [i for i, r in enumerate(out) if float(r[0].split('m3=')[1]) == m3]
            s2 = 1+2*m3; M = 2+m3; lag = np.pi/np.sqrt(2)*s2**1.5/np.sqrt(M)
            j = idx[int(np.argmax(A[idx, 2]))]
            print(f"   m3={m3}: {len(idx)} orbits, largest gap* {A[j,2]:.4f} ({out[j][0]}); Lagrange homothetic lifetime {lag:.4f}; ratio {A[j,2]/lag:.4f}")
