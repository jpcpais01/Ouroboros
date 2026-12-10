# Compare word length L_f with the S3-symmetric syzygy length ell_syz (reflection-group length
# in W = Z2*Z2*Z2 of the ideal triangle) as predictors of T* = T|E|^{3/2} on Li-Liao's 695 orbits.
# a = s_R s_M, b = s_L s_M (Suvakov convention as derived: a cw around right puncture, b ccw around left)
# => cancellations at adjacent aB, bA (convention X). Convention Y (ab, BA) tested as alternative.
import csv, numpy as np, sys
rows = list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else 'data/liao2017_equal_mass.csv')))
S = {'a':('R','M'),'A':('M','R'),'b':('L','M'),'B':('M','L')}
def syz(word, Smap):
    seq = [s for ch in word for s in Smap[ch]]
    # cyclic free reduction in Z2*Z2*Z2 (s s = 1)
    st = []
    for s in seq:
        if st and st[-1]==s: st.pop()
        else: st.append(s)
    while len(st)>1 and st[0]==st[-1]: st = st[1:-1]
    return st
SY = {'a':('R','M'),'A':('M','R'),'b':('M','L'),'B':('L','M')}
T = np.array([float(r['Tstar']) for r in rows]); Lf = np.array([int(r['Lf']) for r in rows])
lX = np.array([len(syz(r['word'],S)) for r in rows]); lY = np.array([len(syz(r['word'],SY)) for r in rows])
# exponent sums / abelianization, and syllable counts
def stats(name, x):
    ratio = T/x
    A = np.vstack([x, np.ones_like(x)]).T; coef, res, *_ = np.linalg.lstsq(A, T, rcond=None)
    pred = A@coef; r = T-pred
    print(f"{name:10s} ratio mean {ratio.mean():.4f} sd {ratio.std():.4f} (CV {ratio.std()/ratio.mean():.4f}); "
          f"fit T*={coef[0]:.4f}*x+{coef[1]:+.3f}, rms resid {np.sqrt((r**2).mean()):.3f}, max|rel| {np.max(np.abs(r/T)):.3f}")
print('n orbits', len(rows))
for r,lx,ly in list(zip(rows,lX,lY))[:4]: print(r['cls'],r['n'],r['word'],r['Lf'],lx,ly)
stats('L_f', Lf.astype(float)); stats('syz_X', lX.astype(float)); stats('syz_Y', lY.astype(float))
# per-class
for cl in sorted(set(r['cls'] for r in rows)):
    m = np.array([r['cls']==cl for r in rows])
    print(cl, m.sum(), 'T*/Lf %.3f+-%.3f'%((T/Lf)[m].mean(), (T/Lf)[m].std()), 'T*/syzX %.3f+-%.3f'%((T/lX)[m].mean(), (T/lX)[m].std()), 'T*/syzY %.3f+-%.3f'%((T/lY)[m].mean(), (T/lY)[m].std()))
# does the spread shrink with length? (CLT prediction: sd ~ len^-1/2)
for lo,hi in [(0,20),(20,40),(40,80),(80,160),(160,400)]:
    m=(Lf>=lo)&(Lf<hi)
    if m.sum()>2: print(f"Lf in [{lo},{hi}): n={m.sum():3d}  T*/Lf mean {(T/Lf)[m].mean():.4f} sd {(T/Lf)[m].std():.4f}   T*/syzX mean {(T/lX)[m].mean():.4f} sd {(T/lX)[m].std():.4f}")
np.save('data/scholar_T007_lens.npy', np.vstack([T,Lf,lX,lY]))
