"""CRAFTSMAN T034: the necklace square cores of INTUITIONIST T032 (hoped law rho_inf = 1 + 1/(3 + 2/(r-2))).

Necklace(r, twist): squares k = (a,b,c,d) = (4k,..,4k+3), 1/2-edges ab, bc, cd, da; 1-edges c_k - b_{k+1}, d_k - a_{k+1}
(k mod r), the last pair crossed if twist = 1.  = circular (twist 0) or Moebius (twist 1) ladder with 2r rungs (the 1/2-edges
ab, cd), rails alternately 1/2 (bc, da) and 1.  With the transition system 'rungs' the trail graph is an r-cycle.
For each: min cut (subtour point?), vertex of the subtour polytope? (rank of the tight cut rows on the support, exact over
Q by fraction-free elimination), exact rho_inf (craftsman_T020_rhoinf.rho_core, certified LB == UB).
Usage: python3 craftsman_T034_necklace.py rmax
"""
import sys, time
from fractions import Fraction as Fr
import numpy as np
from craftsman_T020_rhoinf import rho_core


def necklace(r, twist):
    half = []; one = []
    for k in range(r):
        a, b, c, d = 4 * k, 4 * k + 1, 4 * k + 2, 4 * k + 3; kn = (k + 1) % r; an, bn = 4 * kn, 4 * kn + 1
        half += [(a, b), (b, c), (c, d), (a, d)]
        if k == r - 1 and twist:
            an, bn = bn, an
        one += [(min(c, bn), max(c, bn)), (min(d, an), max(d, an))]
    return 4 * r, half, one


def tight_rows(n, half, one):
    """rows (over the support edges) of all tight cuts x(delta S) = 2, S not containing vertex n-1; min cut value (x2)"""
    E = half + one; w = np.array([1] * len(half) + [2] * len(one)); rows = []; mn = 99
    ea = np.array([a for a, b in E]); eb = np.array([b for a, b in E])
    for lo in range(0, 1 << (n - 1), 1 << 18):
        S = np.arange(max(lo, 1), min(lo + (1 << 18), 1 << (n - 1)), dtype=np.int64)
        cr = (((S[:, None] >> ea[None, :]) ^ (S[:, None] >> eb[None, :])) & 1)
        val = cr @ w; mn = min(mn, int(val.min()))
        rows.append(cr[val == 4])
    return np.vstack(rows), mn


def rank_exact(R):
    """rank over Q of a 0/1 matrix (Bareiss-free: python Fractions on the unique rows)"""
    M = [list(map(Fr, r)) for r in np.unique(R, axis=0).tolist()]; rk = 0; ncol = len(M[0])
    for c in range(ncol):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]; piv = M[rk][c]
        for i in range(rk + 1, len(M)):
            if M[i][c] != 0:
                f = M[i][c] / piv; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
        M = M[:rk] + [row for row in M[rk:] if any(row)]
    return rk


if __name__ == '__main__':
    for r in range(3, int(sys.argv[1]) + 1):
        for twist in (0, 1):
            t0 = time.time(); n, half, one = necklace(r, twist)
            R, mn = tight_rows(n, half, one)
            rk = rank_exact(R) if mn >= 4 else None
            if mn < 4:
                print(f"r={r} twist={twist}: n={n}  NOT a subtour point (min cut {Fr(mn, 2)})", flush=True); continue
            LB, UB, nc = rho_core(n, half, one, 'inf')
            law = 1 + 1 / (3 + Fr(2, r - 2))
            print(f"r={r} twist={twist}: n={n} min cut {Fr(mn, 2)}; tight cuts {len(R)}, rank {rk}/{len(half) + len(one)} => vertex: {rk == len(half) + len(one)};"
                  f"  rho_inf = {LB if LB == UB else (LB, UB)} ({nc} columns);  hoped law 1+1/(3+2/(r-2)) = {law}: {'MATCH' if LB == UB == law else 'no'}  [{time.time()-t0:.0f}s]", flush=True)
