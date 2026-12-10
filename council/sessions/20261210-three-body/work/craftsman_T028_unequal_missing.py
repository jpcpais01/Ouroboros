# CRAFTSMAN T028 (b-i follow-up): for the class-A/B unequal-mass orbits whose catalogue word has a half-period
# symmetry, print the dynamical half-period residual (best g) and the full-period closure, to see why 39 of them were
# not accepted by the threshold max(1e-4, 20*closure) in craftsman_T028_unequal_halfperiod.py.
import csv, sys, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from craftsman_T028_unequal_halfperiod import run, reduce_cyclic, word_sym, CONV
W = __file__.rsplit('/', 1)[0]
if __name__ == '__main__':
    R = [r for r in csv.DictReader(open(W + '/data/liao2018_unequal_mass.csv')) if r['cls'][-1] in 'AB']
    jobs = [(f"{r['cls']}_{r['n']}_{r['m3']}", float(r['m3']), float(r['v1']), float(r['v2']), float(r['T'])) for r in R]
    with Pool(4) as P: out = P.map(run, jobs, chunksize=4)
    json.dump([(k, list(map(str, b)), b2, cl) for k, b, b2, cl in out], open(W + '/data/craftsman_T028_unequal_AB.bin', 'w'))
    rej = [(k, b, b2, cl) for k, b, b2, cl in out if not (b[0] < max(1e-4, 20*cl) and b2 > 10*b[0])]
    print(f"A/B orbits {len(out)}; not accepted {len(rej)}")
    for k, b, b2, cl in sorted(rej, key=lambda x: x[3]):
        print(f"  {k:14s} best g=({b[1]},det{b[2]:+d}) residual {b[0]:.2e}  next {b2:.2e}  closure(T) {cl:.2e}")
