"""Two-letter Kepler law test: T* = alpha*n_rot + beta*n_bin on the reduced cyclic syzygy sequence.
n_rot = #cyclic triples (i,j,k) all distinct ('going round'), n_bin = #triples (i,j,i) ('winding round one
binary-collision point'). Uses intuitionist_T0xx_words.py."""
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from intuitionist_T0xx_words import ORBITS, analyse, reduce_cyclic_pairs, middle
import intuitionist_T0xx_words as W
from scipy.integrate import solve_ivp

def redseq(p1, p2, T):
    y0 = np.array([-1,0, 1,0, 0,0, p1,p2, p1,p2, -2*p1,-2*p2], float)
    ev = lambda t, y: W.area(y)
    sol = solve_ivp(W.rhs, (0, T), y0, method="DOP853", rtol=1e-12, atol=1e-12, events=ev)
    ts = sol.t_events[0]
    seq = [middle(sol.y_events[0][k]) for k in range(len(ts)) if 1e-9 < ts[k] < T-1e-6] + [middle(y0)]
    return reduce_cyclic_pairs(seq)

rows = []
skip = {"Butterfly II", "Yin-yang Ib"}   # same orbits as Butterfly I / Yin-yang Ia (same word, same T*)
for nm, (p1, p2, T) in ORBITS.items():
    if nm in skip: continue
    s = redseq(p1, p2, T); n = len(s)
    rot = sum(1 for i in range(n) if len({s[i], s[(i+1)%n], s[(i+2)%n]}) == 3)
    E = 3*(p1*p1+p2*p2) - 2.5
    rows.append((nm, T*abs(E)**1.5, n, rot, n-rot, "".join(map(str, s))))
A = np.array([[r[3], r[4]] for r in rows], float); y = np.array([r[1] for r in rows])
coef, *_ = np.linalg.lstsq(A, y, rcond=None)
A1 = np.array([[r[2]] for r in rows], float); c1, *_ = np.linalg.lstsq(A1, y, rcond=None)
A3 = np.array([[r[3], r[4], 1] for r in rows], float); c3, *_ = np.linalg.lstsq(A3, y, rcond=None)
print("one-parameter  T* = c*n_red:        c = %.4f" % c1[0])
print("two-letter     T* = a*n_rot+b*n_bin: a = %.4f  b = %.4f" % tuple(coef))
print("with intercept: a=%.4f b=%.4f c0=%.4f" % tuple(c3))
print(f"{'orbit':14s} {'T*':>9s} {'n':>4s} {'rot':>4s} {'bin':>4s} {'fit1':>9s} {'res1%':>6s} {'fit2':>9s} {'res2%':>6s}")
for (nm, Ts, n, rot, b, s) in rows:
    f1 = c1[0]*n; f2 = coef[0]*rot + coef[1]*b
    print(f"{nm:14s} {Ts:9.4f} {n:4d} {rot:4d} {b:4d} {f1:9.3f} {100*(Ts-f1)/Ts:6.2f} {f2:9.3f} {100*(Ts-f2)/Ts:6.2f}")
for r in rows: print(r[0], r[5])
