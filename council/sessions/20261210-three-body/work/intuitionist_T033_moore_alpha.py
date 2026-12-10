# INTUITIONIST T033: Moore's eight continued in alpha from 1 to 1.98 (Euler ansatz, half-period shooting);
# nontrivial Floquet multipliers at selected alpha: elliptic (Newton) -> hyperbolic (towards the strong force).
import numpy as np, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import intuitionist_T033_eights as E
from intuitionist_T033_alpha2 import refine, M0
al, H = 1.0, [(1.0, M0)]
targets = [1.05, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 1.95, 1.98]
grid = sorted(set(np.round(np.concatenate([np.arange(1.0, 1.98, 0.01), targets]), 6)))[1:]
for a2 in grid:
    pred = H[-1][1] if len(H) < 2 else H[-1][1] + (H[-1][1] - H[-2][1])*(a2 - H[-1][0])/(H[-1][0] - H[-2][0])
    p, r, sv = refine(pred, a2, cap=0.02)
    H.append((a2, p))
    if any(abs(a2 - t) < 1e-9 for t in targets):
        Mo = E.monodromy(p, a2); ev = np.linalg.eigvals(Mo)
        nt = sorted(ev, key=lambda e: abs(e - 1))[-4:]
        print(f"alpha={a2:.3f} res {r:.1e} E={E.energy(p[0], p[1], a2):+.5f} T={p[2]:.6f} | " +
              "  ".join(f"{e.real:+.5f}{e.imag:+.5f}i(|{abs(e):.5f}|)" for e in nt), flush=True)
