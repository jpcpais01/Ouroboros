# CRAFTSMAN T018: spot-check the published syzygy strings of the 2404.16526 set against our own integration.
import sys, random, numpy as np, io, contextlib
from multiprocessing import Pool
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from craftsman_T018_syzygy_times import run
with contextlib.redirect_stdout(io.StringIO()):
    from craftsman_T018_analyze_times import reduce_with_times, canon
from craftsman_T018_euler6333 import reduce_cyclic
D = sys.argv[1]
nums = [l.split() for l in open(D + '/e_100_12431.txt') if l.strip()]
syz = [l.split() for l in open(D + '/e_syz_12431.txt') if l.strip()]
random.seed(7); idx = random.sample(range(len(nums)), 60)
jobs = [(str(i), float(nums[i][0]), float(nums[i][1]), float(nums[i][2]), 1.0) for i in idx]
if __name__ == '__main__':
    with Pool(4) as p: out = p.map(run, jobs)
    agree = rawagree = bad = 0
    for i, o in zip(idx, out):
        if o['fix_err'] > 1e-4: bad += 1; continue
        raw_pub = [int(c) for c in syz[i][0]][:-1]
        mine_raw = o['mids']; mine = [m for t, m in reduce_with_times(o['times'], mine_raw, o['T'])]
        pub = [int(c) for c in reduce_cyclic([str(c) for c in raw_pub])]
        agree += canon(mine) == canon(pub); rawagree += len(mine_raw) == len(raw_pub)
    print(f'sampled 60; bad closure {bad}; reduced sequences agree (up to S3, rotation, reversal): {agree}/{60-bad}; raw counts (with stutters) agree: {rawagree}/{60-bad}')
