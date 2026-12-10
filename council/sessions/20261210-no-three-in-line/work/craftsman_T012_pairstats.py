# CRAFTSMAN T012: Question Q in data. Pair/incidence statistics of all labeled 2n no-three-in-line
# configurations (exhaustive, from craftsman_T012_enum.c) versus uniform random 2-regular 0/1 matrices
# (configuration model with rejection = exactly uniform).
# Usage: python3 craftsman_T012_pairstats.py n solfile.bin [R]
import sys, numpy as np
from math import gcd
rng = np.random.default_rng(12345)

def tables(n):
    # for every ordered difference (dx,dy) with |dx|,|dy|<n: gcd, height h of primitive direction
    G = np.zeros((2*n, 2*n), int)
    for a in range(-n+1, n):
        for b in range(-n+1, n):
            G[a+n, b+n] = gcd(abs(a), abs(b))
    return G

def pair_arrays(n):
    N = 2*n
    I, J = np.triu_indices(N, 1)
    return I, J

def feats(Px, Py, n, G, I, J):
    """Px,Py: (B, 2n) int arrays. Returns dict of (B,) arrays."""
    dx = Px[:, J] - Px[:, I]; dy = Py[:, J] - Py[:, I]
    nonax = (dx != 0) & (dy != 0)
    g = G[dx+n, dy+n]
    g = np.where(g == 0, 1, g)
    sx = dx//g; sy = dy//g
    ax, ay = np.abs(sx), np.abs(sy)
    h = np.maximum(ax, ay)
    # number of grid points on the line through p=(Px[I],Py[I]) with direction (sx,sy)
    x0 = Px[:, I]; y0 = Py[:, I]
    BIG = 10**6
    def steps(c, s):  # forward steps from c in direction s staying in [0,n)
        with np.errstate(divide='ignore', invalid='ignore'):
            f = np.where(s > 0, (n-1-c)//np.where(s == 0, 1, s), np.where(s < 0, c//np.where(s == 0, 1, -s), BIG))
        return f
    fwd = np.minimum(steps(x0, sx), steps(y0, sy))
    bwd = np.minimum(steps(x0, -sx), steps(y0, -sy))
    L = 1 + fwd + bwd
    out = {}
    w = nonax.astype(float)
    out['I'] = ((L-2)*w).sum(1)
    out['Phi'] = ((g-1)*w).sum(1)           # interior incidences
    out['Iext'] = out['I'] - out['Phi']      # exterior incidences
    bands = [(1, 1), (2, 3), (4, 7), (8, 10**9)]
    for lo, hi in bands:
        m = w*((h >= lo) & (h <= hi))
        out[f'I_h{lo}'] = ((L-2)*m).sum(1)
        out[f'npair_h{lo}'] = m.sum(1)
    for d in (2, 3, 4, 5, 6):
        out[f'Phi_{d}'] = (w*(g % d == 0)).sum(1)
    # all pairs (incl. axis) congruent mod d: pure marginal object sum_classes C(N_rs,2)
    for d in (2, 3):
        cong = ((dx % d) == 0) & ((dy % d) == 0)
        out[f'cong_{d}'] = cong.sum(1).astype(float)
    # pairs whose line has exactly L grid points, for L small (short lines near corners)
    out['short_L<=3'] = (w*(L <= 3)).sum(1)
    out['sumL2'] = (w*(L-2)**2).sum(1)
    return out

def load_solutions(fn, n):
    a = np.fromfile(fn, dtype=np.uint8).reshape(-1, 2*n).astype(int)
    Py = np.repeat(np.arange(n), 2)[None, :].repeat(a.shape[0], 0)
    return a, Py

def random_2reg(n, R):
    out = []
    rows = np.repeat(np.arange(n), 2)
    while len(out) < R:
        cols = rng.permutation(rows)
        # pair row-stub i with column cols[i]; check simplicity
        key = rows*n + cols
        if len(np.unique(key)) == 2*n:
            # order: row-major, sort within row
            order = np.lexsort((cols, rows))
            out.append(cols[order])
    Px = np.array(out)
    Py = np.repeat(np.arange(n), 2)[None, :].repeat(R, 0)
    return Px, Py

if __name__ == '__main__':
    n = int(sys.argv[1]); fn = sys.argv[2]; R = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    G = tables(n); I, J = pair_arrays(n)
    Sx, Sy = load_solutions(fn, n)
    Rx, Ry = random_2reg(n, R)
    fs = feats(Sx, Sy, n, G, I, J)
    fr = {}
    for k in range(0, R, 5000):
        f = feats(Rx[k:k+5000], Ry[k:k+5000], n, G, I, J)
        for key in f: fr.setdefault(key, []).append(f[key])
    fr = {k: np.concatenate(v) for k, v in fr.items()}
    print(f"n={n}  #solutions={len(Sx)}  #random={R}")
    print(f"{'stat':>12} {'sol_mean':>9} {'sol_min':>8} {'sol_max':>8} {'rnd_mean':>9} {'rnd_sd':>7} {'rnd_min':>8} {'z':>6} {'pct':>6} {'rel':>7}")
    for key in fs:
        s, r = fs[key], fr[key]
        z = (s.mean()-r.mean())/r.std() if r.std() > 0 else 0
        pct = (r < s.mean()).mean()*100
        rel = (s.mean()-r.mean())/r.mean() if r.mean() != 0 else 0
        print(f"{key:>12} {s.mean():9.2f} {s.min():8.1f} {s.max():8.1f} {r.mean():9.2f} {r.std():7.2f} {r.min():8.1f} {z:6.2f} {pct:6.1f} {rel:7.3f}")
    np.savez(f'/tmp/cr/feats{n}.npz', **{'S_'+k: v for k, v in fs.items()}, **{'R_'+k: v for k, v in fr.items()})
