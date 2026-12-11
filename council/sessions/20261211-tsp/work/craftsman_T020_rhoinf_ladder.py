"""CRAFTSMAN T020: Law 1 beyond the exhaustive range.  The core L_r: cycle 0..N-1 (x = 1/2), N = 2r + 6, chords (x = 1)
03, 1-(4+r), 2-(5+r) and the ladder i <-> N+3-i for i = 4..3+r.  Prediction: rho_inf = 1 + 1/(3 + 2/r) = (4N-20)/(3N-14).
Also prints rho_l for finite l (all chords subdivided l times) for small r.
Usage: python3 craftsman_T020_rhoinf_ladder.py RMAX"""
import sys, time
from fractions import Fraction as Fr
from craftsman_T020_rhoinf import rho
from craftsman_T011_core import tight_cuts
from craftsman_T011_cv_hunt import graph

for r in range(1, int(sys.argv[1]) + 1):
    N = 2 * r + 6; p = [0] * N
    ch = [(0, 3), (1, 4 + r), (2, 5 + r)] + [(i, N + 3 - i) for i in range(4, 4 + r)]
    for a, b in ch:
        p[a] = b; p[b] = a
    assert sorted(p) == list(range(N))
    t0 = time.time(); LB, UB, nc = rho(N, tuple(p), 'inf')
    pred = 1 + 1 / (3 + Fr(2, r))
    fin = ""
    if N <= 12:
        vals = []
        for l in (1, 2, 3, 4):
            a, b, _ = rho(N, tuple(p), 'gen', Fr(l - 1, l)); vals.append(f"l={l}: {a if a == b else (a, b)}")
        fin = "   finite l: " + ", ".join(vals)
    print(f"r={r} N={N}: 4-edge-connected {tight_cuts(N, graph(tuple(p), N)) is not None if N <= 16 else 'not tested'};  rho_inf = {LB if LB == UB else (LB, UB)}"
          f"   predicted {pred}   match {LB == UB == pred}   columns {nc}  [{time.time()-t0:.0f}s]{fin}", flush=True)
