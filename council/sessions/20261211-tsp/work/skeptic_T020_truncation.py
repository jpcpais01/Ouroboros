"""SKEPTIC T020: the truncation law.  Gamma bridgeless cubic; x = truncation point (1/2 on the triangles, each old edge a
1-path with ell edges).  For a perfect matching N of Gamma: F_N = unmatched paths once, matched paths doubled, and in every
triangle the two edges at the corner of its matched path.  Claim: F_N is a tour for every N, and if N has edge marginals
1/3 then E F_N = (4/3) x exactly (no 1/2-edge doubled).  Exact check on the two Q-kill graphs of T019 (ell=2, n=27),
on ell = 1..4, and on the Petersen graph and K4 as Gamma."""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from skeptic_T020_audit import is_tour

def pms(n, GE):
    out = []
    def rec(free, M):
        if not free:
            out.append(tuple(M)); return
        v = min(free)
        for k, (a, b) in enumerate(GE):
            if v in (a, b) and a in free and b in free:
                rec(free - {a, b}, M + [k])
    rec(frozenset(range(n)), [])
    return out

def build(n, GE, ell):
    slot = {}; nv = 0; edges = []; x = []; tri = {}
    for v in range(n):
        inc = [k for k, e in enumerate(GE) if v in e]
        assert len(inc) == 3
        for k in inc:
            slot[(v, k)] = nv; nv += 1
        for k in inc:          # triangle edge opposite the corner of k
            a, b = [slot[(v, j)] for j in inc if j != k]
            tri[(v, k)] = len(edges); edges.append((a, b)); x.append(Fr(1, 2))
    paths = []
    for k, (u, v) in enumerate(GE):
        chain = [slot[(u, k)]] + list(range(nv, nv + ell - 1)) + [slot[(v, k)]]; nv += ell - 1
        idx = []
        for a, b in zip(chain, chain[1:]):
            idx.append(len(edges)); edges.append((a, b)); x.append(Fr(1))
        paths.append(idx)
    return nv, edges, x, tri, paths

graphs = {'prism': (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]),
          'K33': (6, [(i, 3 + j) for i in range(3) for j in range(3)]),
          'K4': (4, list(itertools.combinations(range(4), 2))),
          'Petersen': (10, [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)])}
for name, (n, GE) in graphs.items():
    P = pms(n, GE)
    A = np.array([[1.0 if k in N else 0.0 for N in P] for k in range(len(GE))])
    res = linprog(np.zeros(len(P)), A_eq=np.vstack([A, np.ones(len(P))]), b_eq=[1 / 3] * len(GE) + [1], bounds=[(0, None)] * len(P), method='highs')
    lam = [Fr(float(v)).limit_denominator(1000) for v in res.x]
    okm = sum(lam) == 1 and all(sum(l for l, N in zip(lam, P) if k in N) == Fr(1, 3) for k in range(len(GE))) and min(lam) >= 0
    for ell in (1, 2, 3, 4):
        nv, edges, x, tri, paths = build(n, GE, ell)
        tot = [Fr(0)] * len(edges); allt = True
        for l, N in zip(lam, P):
            F = [0] * len(edges)
            for k in range(len(GE)):
                for e in paths[k]:
                    F[e] = 2 if k in N else 1
            for (v, k), e in tri.items():
                # triangle edge opposite corner k is used iff the matched path at v is NOT k
                mk = [j for j in N if v in GE[j]][0]
                F[e] = 0 if mk == k else 1
            allt &= is_tour(nv, edges, F)
            for e in range(len(edges)):
                tot[e] += l * F[e]
        print(f"{name}: {len(P)} perfect matchings, exact 1/3-law found: {okm}; ell={ell}: n={nv}, every F_N a tour: {allt}, "
              f"E F = (4/3) x exactly: {all(t == Fr(4, 3) * xe for t, xe in zip(tot, x))}", flush=True)
    # also: F_N is a tour for EVERY perfect matching (not only those in the law)
