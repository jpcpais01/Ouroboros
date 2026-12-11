import sys, random
sys.path.insert(0, '.')
import skeptic_T012_audit as A
rng = random.Random(11)
for name, (n, E0) in [("prism", A.envelope(0,0,0)), ("E(0,0,1)", A.envelope(0,0,1)), ("E(0,1,1)", A.envelope(0,1,1)), ("E(1,1,1)", A.envelope(1,1,1))]:
    row = []
    for root in range(n):
        E = A.relabel(n, E0, root); T = A.tight_sets(n, E)
        w0 = 9; w1 = 9; b1 = 0
        for rep in range(12):
            L = A.laminar_family(n, T, rng)
            v0 = A.lam_value(n, E, L, False); v1 = A.lam_value(n, E, L, True)
            w0 = min(w0, v0); w1 = min(w1, v1); b1 = max(b1, v1)
        row.append((root, round(w0,4), round(w1,4), round(b1,4)))
    print(name, "per root: (root, min_L p_L, min_L p_L^{R1}, max_L p_L^{R1})")
    for r in row: print("   ", r)
n, E0 = A.envelope(2,2,2)
for root in (0, 6):
    E = A.relabel(n, E0, root); T = A.tight_sets(n, E)
    L = A.laminar_family(n, T, rng)
    print("E(2,2,2) root", root, "|L|", len(L), "p_L", round(A.lam_value(n, E, L, False),4), "R1", round(A.lam_value(n, E, L, True),4))
