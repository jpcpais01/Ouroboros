# CRAFTSMAN T012: summary table for Question Q: where do solutions sit between the 2-regular floor of I
# (SA minimum, an upper estimate of the true minimum) and the uniform mean E[I] (exact formula)?
import sys, os, numpy as np
sys.path.insert(0, '.')
from craftsman_T012_pairstats import tables, pair_arrays, feats, load_solutions
from craftsman_T012_floorB1 import EI, B1
floors = {}
for fn in ['/tmp/cr/floors.txt', '/tmp/cr/floors2.txt']:
    if os.path.exists(fn):
        for line in open(fn):
            if line.startswith('n='):
                n = int(line.split()[0][2:]); v = int(line.split('min_found=')[1].split()[0])
                floors[n] = min(v, floors.get(n, 10**9))
floors.setdefault(8,52); floors[9]=min(floors.get(9,95),95); floors[12]=min(floors.get(12,240),240); floors[14]=min(floors.get(14,380),380)
print(f"{'n':>3} {'src':>5} {'#sol':>6} {'E[I]':>8} {'floor':>7} {'B1':>6} {'solmin':>7} {'solmean':>8} {'solmax':>7} {'floor/E':>7} {'mean/E':>7} {'press':>6} {'rho_max':>7}")
for n in range(6, 41):
    ex = f'/tmp/cr/sol{n}.bin'; sa = f'/tmp/cr/sf{n}.bin'
    fn, src = (ex, 'exh') if os.path.exists(ex) and os.path.getsize(ex) > 0 and n <= 12 else ((sa, 'SA') if os.path.exists(sa) and os.path.getsize(sa) > 0 else (None, None))
    if fn is None or n not in floors: continue
    G = tables(n); I, J = pair_arrays(n); Sx, Sy = load_solutions(fn, n)
    v = feats(Sx, Sy, n, G, I, J)['I']; E = EI(n); f = floors[n]; b1 = B1(n, 30)[0]
    print(f"{n:3d} {src:>5} {len(v):6d} {E:8.1f} {f:7d} {b1:6.0f} {v.min():7.0f} {v.mean():8.1f} {v.max():7.0f} {f/E:7.3f} {v.mean()/E:7.3f} {(E-v.mean())/(E-f):6.3f} {(v.max()-f)/(E-f):7.3f}")
