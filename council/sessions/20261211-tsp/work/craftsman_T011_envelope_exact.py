"""CRAFTSMAN T011 (a): 'tours inside 2x lose nothing' at the Benoit-Boyd / Cook-Hougardy-Petrich extremal points.
For every E(a,b,c), a<=b<=c, a+b+c = n-6:   exact p*(2x) (certified), and the exact lower bound on rho_T(x)
(doubling allowed) from the dual cut metric + exact Held-Karp.  Compare with CHP Table 4 (max gap at n vertices).
Usage: python3 craftsman_T011_envelope_exact.py nmin nmax
"""
import sys, time
from fractions import Fraction as Fr
from craftsman_T011_core import pstar, rhoT_lower, envelope

CHP = {6: Fr(10, 9), 7: Fr(9, 8), 8: Fr(8, 7), 9: Fr(7, 6), 10: Fr(20, 17), 11: Fr(19, 16), 12: Fr(6, 5),
       13: Fr(35, 29), 14: Fr(17, 14), 15: Fr(11, 9), 16: Fr(27, 22), 17: Fr(53, 43), 18: Fr(26, 21)}
nmin, nmax = int(sys.argv[1]), int(sys.argv[2])
for n in range(nmin, nmax + 1):
    best = None
    for a in range(0, n - 5):
        for b in range(a, n - 5):
            c = n - 6 - a - b
            if c < b:
                continue
            t0 = time.time()
            nn, E = envelope(a, b, c)
            LB, UB, S, em, R, wc = pstar(nn, E, want=True)
            lo = rhoT_lower(nn, E, S, em, wc) if nn <= 15 else None
            tag = "EXACT" if LB == UB else "BRACKET"
            eq = "" if lo is None else ("  rho_T >= %s  => inside-2x %s" % (lo, "LOSES NOTHING (rho_T = 2-p*)" if lo == 2 - LB and LB == UB else "?? strict or uncertified"))
            print(f"n={n} E({a},{b},{c}): 4-cuts={len(S)} validR={len(R)}  p*={LB}{'' if LB==UB else ' .. '+str(UB)} [{tag}]  2-p*={2-LB}{eq}  ({time.time()-t0:.1f}s)", flush=True)
            if best is None or 2 - LB > best[0]:
                best = (2 - LB, (a, b, c))
    print(f"   n={n}: max over E(a,b,c) of 2-p* = {best[0]} at {best[1]};  CHP max gap = {CHP.get(n)}  ->  {'MATCH' if best[0]==CHP.get(n) else 'DIFFERENT'}", flush=True)
