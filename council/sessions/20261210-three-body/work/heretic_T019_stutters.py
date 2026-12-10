# HERETIC T019 (E): the cost of a stutter.  Raw syzygy strings (Hristov-Hristova 2024, Euler set) contain
# back-and-forth crossings of one arc ("k k").  Reduced law for the topology + sigma per removed syzygy.
import numpy as np
from collections import Counter
from heretic_T019_common import *
from heretic_T019_kepler_runs import F
eu = load_euler()
rows = []
for r in eu:
    d = digits(r['s'])
    if d is None: continue
    a = [x for x, p in d]
    raw = r['raw']; n = len(raw)
    # stutter blocks: maximal cyclic runs of equal consecutive letters in the raw string
    blocks = []
    if r['nst']:
        i0 = next(i for i in range(n) if raw[i] != raw[i-1])
        k = 1
        for i in range(1, n+1):
            if raw[(i0+i) % n] == raw[(i0+i-1) % n]: k += 1
            else:
                if k > 1: blocks.append(k)
                k = 1
    rows.append(dict(Ts=r['Ts'], P=len(a), g=sum(F(x)-F(1) for x in a), par=sum(1 for x in a if x >= 3 and x % 2),
                     nst=r['nst'], blocks=blocks, a=a, n=len(r['s'])))
y = np.array([r['Ts'] for r in rows]); nst = np.array([r['nst'] for r in rows], float)
X0 = np.array([[r['P'], r['g'], r['par']] for r in rows], float)
m0 = nst == 0
c0, *_ = np.linalg.lstsq(X0[m0], y[m0], rcond=None)
print(f'reduced law fitted on stutter-free orbits: c1={c0[0]:.4f} g={c0[1]:.4f} parity={c0[2]:.4f}')
resid = y - X0@c0
ms = ~m0
print(f'orbits with stutters: {ms.sum()};  excess time (T* - reduced law): median {np.median(resid[ms]):.2f}')
sig = resid[ms]/nst[ms]
print(f'excess per stutter syzygy: median {np.median(sig):.4f}  mean {sig.mean():.4f}  IQR {np.quantile(sig,.25):.3f}-{np.quantile(sig,.75):.3f}')
s1 = np.sum(resid[ms]*nst[ms])/np.sum(nst[ms]**2)
e = (X0@c0 + s1*nst - y)/y
print(f'law + sigma*n_stutter, sigma={s1:.4f} (LS): rel rms on stutter orbits {np.sqrt(np.mean(e[ms]**2))*100:.2f}% (median {np.median(e[ms])*100:+.2f}%), all {np.sqrt(np.mean(e**2))*100:.2f}%')
# block-length structure: cost per block of length L (L syzygies with the same middle body; L-1 of them removed... )
bl = Counter(L for r in rows for L in r['blocks']); print('stutter block lengths (raw run length of one letter):', sorted(bl.items())[:20])
# regress excess on: number of blocks and number of removed syzygies
Xb = np.array([[len(r['blocks']), r['nst']] for r in rows], float)[ms]
cb, *_ = np.linalg.lstsq(Xb, resid[ms], rcond=None); eb = (X0[ms]@c0 + Xb@cb - y[ms])/y[ms]
print(f'excess = {cb[0]:.3f}*#blocks + {cb[1]:.3f}*#removed syzygies: rel rms {np.sqrt(np.mean(eb**2))*100:.2f}%')
# distribution in sigma by the number of removed syzygies
for lo, hi in [(2, 4), (4, 10), (10, 20), (20, 40), (40, 200)]:
    mm = ms & (nst >= lo) & (nst < hi)
    if mm.sum(): print(f'  removed in [{lo},{hi}): N={mm.sum():4d} excess/removed median {np.median(resid[mm]/nst[mm]):.4f}  (sd {np.std(resid[mm]/nst[mm]):.3f})')
# Is the excess proportional to the RAW count, i.e. is a stutter syzygy just another syzygy at the pass price?
print(f'compare: pass cost c1 = {c0[0]:.4f};  figure-eight per syzygy 9.2377/6 = {9.2376812507/6:.4f}')
# the pure figure-eight class with stutters (reduced = (1)^6): T* vs raw count
fe = [r for r in rows if r['n'] == 6 and r['a'] == [1]*6]
for r in sorted(fe, key=lambda r: r['Ts'])[:30]:
    if r['nst']: print(f'  eight class + {r["nst"]:3d} stutter syzygies: T*={r["Ts"]:.4f}  (T*-9.2377)/nst = {(r["Ts"]-9.2376812507)/r["nst"]:.4f}  blocks {r["blocks"]}')
