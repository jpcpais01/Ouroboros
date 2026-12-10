# CRAFTSMAN T028 (c): independent test of the Heretic's episode law (T019)
#   F(a) = [ (pi a/4)^{2/3} + (2 pi/sqrt3)^{2/3} ]^{3/2}       (equal masses, |E|=1, no fitted parameter)
# Episode = Heretic's definition (heretic_T019_parity_an.py, 'full excursion'): a pass j followed by k-1 >= 1 turns
# and the next pass j+k; digit a = k; D(a) = t_{j+k+1} - t_{j-1}, the time between the two flanking syzygies
# (third body in the middle), in scale-invariant units t*|E|^{3/2}.
# Differences from the Heretic's run: (1) orbits integrated over HALF a period and completed by the reversor
# (craftsman_T018_syzygy_times.run), so no full-period drift and NO selection by closure error; (2) all stutter-free
# Euler-set orbits with a_max >= 3 (not only >= 5), and (3) a second, disjoint catalogue: Li-Liao 2017 (T018 times).
# usage: python3 craftsman_T028_episodes.py [integrate]     (integrate: ~15 min on 4 cores, writes data/*.bin)
import sys, json, numpy as np, collections
from multiprocessing import Pool
sys.path.insert(0, __file__.rsplit('/', 1)[0])
W = __file__.rsplit('/', 1)[0]
def F(a): return ((np.pi*a/4)**(2/3) + (2*np.pi/np.sqrt(3))**(2/3))**1.5
def episodes(times, mids, Tstar):
    s = mids; n = len(s); t = list(times)
    if any(s[i] == s[(i+1) % n] for i in range(n)): return None            # stutter-free only
    alt = [s[(i+1) % n] == s[(i-1) % n] for i in range(n)]
    if all(alt): return []
    out = []
    for j in range(n):
        if not alt[j] and alt[(j+1) % n]:                  # pass j opens a turn run; next pass at j+k
            k = 1
            while alt[(j+k) % n]: k += 1
            t0, t1 = t[(j-1) % n], t[(j+k+1) % n]        # flanking syzygies (third body in the middle)
            out.append((k, (t1 - t0) % Tstar))
    return out
def table(name, eps):
    by = collections.defaultdict(list)
    for a, d in eps: by[a].append(d)
    print(f"\n== {name}: {sum(len(v) for v in by.values())} episodes")
    print("  a     N    D median   D mean    F(a)   (Dmed-F)/F   IQR/F")
    for a in sorted(by):
        if len(by[a]) < 4: continue
        x = np.array(by[a]); q1, q3 = np.quantile(x, [.25, .75])
        print(f"  {a:2d} {len(x):5d}  {np.median(x):8.3f} {x.mean():8.3f} {F(a):8.3f}   {np.median(x)/F(a)-1:+.3f}     {(q3-q1)/F(a):.3f}")
    return by
def euler_jobs():
    nums = [l.split() for l in open('/tmp/sofia/e_100_12431.txt') if l.strip()]
    syz = [l.split() for l in open('/tmp/sofia/e_syz_12431.txt') if l.strip()]
    seen = set(); jobs = []
    for (vx, vy, T, Ts), (raw, c) in zip(nums, syz):
        key = round(float(Ts), 7)
        if key in seen: continue
        seen.add(key); r = raw[:-1]; n = len(r)
        if any(r[i] == r[(i+1) % n] for i in range(n)): continue
        alt = [r[(i+1) % n] == r[(i-1) % n] for i in range(n)]
        if all(alt): continue
        # max run of turns
        best = 0; run = 0
        for x in alt + alt:
            run = run + 1 if x else 0; best = max(best, run)
        if best + 1 >= 3: jobs.append((f"E{len(jobs)}", float(vx), float(vy), float(T), 1.0))
    return jobs
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'integrate':
        from craftsman_T018_syzygy_times import run
        jobs = euler_jobs(); print("Euler orbits with a_max >= 3:", len(jobs), flush=True)
        with Pool(4) as p: out = p.map(run, jobs, chunksize=2)
        json.dump(out, open(W + '/data/craftsman_T028_euler_syztimes.bin', 'w'))
    res = {}
    for name, fn in (("Li-Liao 2017 (T018 half-period integrations)", 'craftsman_T018_syztimes.bin'),
                     ("Euler set, stutter-free, a_max>=3, half-period+reversor, no closure selection", 'craftsman_T028_euler_syztimes.bin')):
        try: O = json.load(open(W + '/data/' + fn))
        except FileNotFoundError: continue
        eps = []; fe = []
        for o in O:
            s = abs(float(o['E']))**1.5; Ts = float(o['T'])*s
            e = episodes([x*s for x in o['times']], o['mids'], Ts)
            if e is None: continue
            eps += e; fe.append(float(o['fix_err']))
        print(f"\n{name}: orbits used {len(fe)}, reversor fix residual median {np.median(fe):.1e}, 95% {np.quantile(fe,.95):.1e}")
        res[name] = table(name, eps)
        # same-parity steps
        med = {a: np.median(v) for a, v in res[name].items() if len(v) >= 4}
        st = [(a, med[a+2]-med[a], F(a+2)-F(a)) for a in sorted(med) if a+2 in med and a >= 2]
        print("  D(a+2)-D(a) vs F(a+2)-F(a): " + ", ".join(f"a={a}: {d:.2f}/{f:.2f}" for a, d, f in st))
