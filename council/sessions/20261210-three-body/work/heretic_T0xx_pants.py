# One-parameter family of S3-symmetric hyperbolic structures on the pair of pants (shape sphere minus collisions):
# traces (tr a, tr b, tr aB) = (t, t, -t); t=2 cusps (Gamma(2)), t>2 geodesic boundary, t<2 cone points.
# Fit T* = c * ell_t(w), scan t.  Uses mpmath for long words.
import csv, numpy as np, mpmath as mp
mp.mp.dps = 40
rows = list(csv.DictReader(open('heretic_liao2017.csv')))
T = np.array([float(r['Tstar']) for r in rows])
def gens(t):
    # a = [[t,-1],[1,0]]; choose C with tr C = t and tr(a C) = -t, then b = C^{-1} so that a B = a C.
    # C = [[0, s],[-1/s, t]]: tr(aC) = 1/s + s*... compute generally and solve numerically for s.
    a = mp.matrix([[t, -1], [1, 0]])
    s = (-t + mp.sqrt(mp.mpc(t * t - 4))) / 2      # tr(aC) = s + 1/s = -t (complex s for t<2: real character)
    C = mp.matrix([[0, s], [-1 / s, t]])
    b = C ** -1
    return {'a': a, 'A': a ** -1, 'b': b, 'B': C}
def ell(word, G):
    X = mp.eye(2)
    for ch in word: X = X * G[ch]
    tr = abs(mp.re(X[0, 0] + X[1, 1]))
    return float(2 * mp.acosh(tr / 2)) if tr > 2 else 0.0
for t in [1.2, 1.6, 2.0, 2.2, 2.5, 3.0, 4.0, 6.0]:
    G = gens(mp.mpf(t))
    chk = [float(mp.re(G['a'][0,0]+G['a'][1,1])), float(mp.re(G['b'][0,0]+G['b'][1,1])), float(mp.re((G['a']*G['B'])[0,0]+(G['a']*G['B'])[1,1]))]
    l = np.array([ell(r['word'], G) for r in rows])
    c = np.dot(l, T) / np.dot(l, l); rel = (T - c * l) / T
    print(f't={t:4.1f} traces {np.round(chk,3)}  c={c:.4f}  rms={np.sqrt(np.mean(rel**2)):.4f} max={np.abs(rel).max():.4f}', flush=True)
