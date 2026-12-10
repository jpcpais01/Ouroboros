# CRAFTSMAN T046 (stand-behind check of D-020 "38 brake orbits"): per-orbit min K/|E| over the half period for the
# 38 Euler-set orbits whose syzygy string reduces to the empty word.  Uses the Heretic's T019 integrator unchanged.
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from multiprocessing import Pool
from heretic_T019_common import load_euler
from heretic_T019_brake import run
if __name__ == '__main__':
    triv = [r for r in load_euler() if len(r['s']) == 0]
    with Pool(4) as p: R = p.map(run, [(r['vx'], r['vy'], r['T']) for r in triv])
    k = np.array([x[0] for x in R])
    for r, x in sorted(zip(triv, k), key=lambda z: z[1]):
        print(f"T*={r.get('Ts', r['T']):10.4f}  min K/|E| = {x:.2e}")
    print(f"N={len(k)}; min K/|E| < 1e-4 (brake within grid resolution): {(k < 1e-4).sum()};  >= 1e-3: {(k >= 1e-3).sum()}")
