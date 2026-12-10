# CRAFTSMAN T040: the S/A merger in alpha.  For alpha near the merger, refine S (symmetric) and A (asymmetric) at the
# same alpha, compare T*, the asymmetry delta (|a|-1 at T/2), the shooting Jacobian's smallest singular value, and
# S's nontrivial Floquet multipliers (Intuitionist's monodromy).  Pitchfork normal form predicts
# delta^2 ~ (alpha - alpha*), T*_A - T*_S ~ (alpha - alpha*)^2, a multiplier of S through +1 at alpha*.
import numpy as np, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import intuitionist_T033_eights as E
from craftsman_T040_pitch import refine, delta, P0
W = __file__.rsplit('/', 1)[0]
def load(fn):
    L = [l.split() for l in open(W + '/' + fn) if l[0] in '01']
    return np.array([[float(x) for x in l[:4]] for l in L])
A = np.vstack([load('craftsman_T040_pitch_A_down.out'), load('craftsman_T040_pitch_A_up.out')])
S = load('craftsman_T040_pitch_S_down.out')
S = np.vstack([[1.0, *P0['S']], S])
def near(B, al):
    o = np.argsort(B[:, 0]); B = B[o]
    return np.array([np.interp(al, B[:, 0], B[:, k]) for k in (1, 2, 3)])   # linear interpolation along the branch
als = [1.0, 0.998, 0.996, 0.995, 0.994, 0.9935, 0.993, 0.9928, 0.9926, 0.9925, 0.9924, 0.99236, 0.99234]
print(" alpha     T*_S            T*_A            (T*_A-T*_S)/T*_S   delta_A=|a|-1   delta^2     svmin_S    svmin_A")
rows = []
for al in als:
    pS, rS, svS = refine(near(S, al), al); pA, rA, svA = refine(near(A, al), al)
    dA = abs(delta(pA, al)[0]); dS = abs(delta(pS, al)[0])
    tS, tA = E.tstar(*pS, al), E.tstar(*pA, al)
    ok = rS < 1e-9 and rA < 1e-9 and dS < 1e-6 and dA > 1e-6
    rows.append((al, tS, tA, dA, ok))
    print(f"{al:.5f}  {tS:.10f}  {tA:.10f}  {(tA-tS)/tS:+.4e}        {dA:.4e}      {dA*dA:.4e}  {svS[-1]:.3e}  {svA[-1]:.3e}  {'ok' if ok else 'CHECK res %.1e %.1e dS %.1e' % (rS, rA, dS)}", flush=True)
R = np.array([r for r in rows if r[4]])
x = R[:, 0]; d2 = R[:, 3]**2
c = np.polyfit(x[-6:], d2[-6:], 1); print(f"\nfit delta^2 = {c[0]:.3f} (alpha - {-c[1]/c[0]:.6f})   [last 6 points]")
ast = -c[1]/c[0]; dT = (R[:, 2]-R[:, 1])/R[:, 1]
m = (x - ast) > 0
s = np.polyfit(np.log(x[m]-ast), np.log(np.abs(dT[m])), 1); print(f"log-log slope of |dT*/T*| vs (alpha-alpha*): {s[0]:.3f}  (pitchfork: 2; Z3 transcritical: 3)")
s2 = np.polyfit(np.log(x[m]-ast), np.log(R[m, 3]), 1); print(f"log-log slope of delta vs (alpha-alpha*): {s2[0]:.3f}  (pitchfork: 1/2)")
print("\nS Floquet multipliers (nontrivial: |e-1|>1e-3 or the 4 farthest from 1):")
for al in (1.0, 0.996, 0.994, 0.993, 0.9926, 0.9925, 0.9924, ast, 0.9922, 0.992, 0.991, 0.989):
    pS, rS, svS = refine(near(S, al), al)
    if abs(delta(pS, al)[0]) > 1e-6: print("  (S refine left the symmetric branch at", al, ")"); continue
    ev = np.linalg.eigvals(E.monodromy(pS, al)); ev = sorted(ev, key=lambda e: abs(e-1))[-4:]
    print(f"  alpha={al:.6f}: " + "  ".join(f"{e.real:+.6g}{e.imag:+.4g}i" for e in ev), flush=True)
print("A Floquet multipliers:")
for al in (1.0, 0.996, 0.993):
    pA, rA, svA = refine(near(A, al), al)
    ev = np.linalg.eigvals(E.monodromy(pA, al)); ev = sorted(ev, key=lambda e: abs(e-1))[-4:]
    print(f"  alpha={al:.6f}: " + "  ".join(f"{e.real:+.6g}{e.imag:+.4g}i" for e in ev), flush=True)
