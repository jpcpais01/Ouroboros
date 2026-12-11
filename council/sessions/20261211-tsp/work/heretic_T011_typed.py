#!/usr/bin/env python3
"""HERETIC T011: typed interface test.
(A) Chain law check: K5 with one vertex replaced by a doubled path of L+1 vertices (pairing M = {e1e2|e3e4}).
    minimise cross mass P[|R cap {e1,e2}| = 1] at the outer 4-cut subject to all marginals >= 1/3.
(B) DP test: degree piece B (simple, no proper 4-cut), root r, root pattern pi (empty or a pair; empty requires
    (B-r)-R connected), marks = a pairing M_w at every non-root vertex w.  LP: max p with P[f in R] >= p (f not at r)
    and cross mass at w w.r.t. M_w >= 2p.  DP holds for that (pi, marks) iff p* >= 1/3.
Usage: python3 heretic_T011_typed.py A | B name
"""
import sys, itertools, numpy as np, networkx as nx
from scipy.optimize import linprog
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from heretic_idea_removal import removable_systems

def star(n, edges):
    st = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        st[u].append(i); st[v].append(i)
    return st

def connected_minus(n, edges, R, skip):
    H = nx.Graph(); H.add_nodes_from(v for v in range(n) if v != skip)
    for i, (u, v) in enumerate(edges):
        if not (R >> i) & 1 and u != skip and v != skip: H.add_edge(u, v)
    return nx.is_connected(H)

def solve(rows_ge, Rs, extra_obj=None):
    """rows_ge: list of functions R->0/1 ; maximise p s.t. sum_R mu_R row(R) >= coef*p. rows are (func, coef)."""
    N = len(Rs)
    if N == 0: return -1.0
    A = np.zeros((len(rows_ge), N + 1)); 
    for i, (fn, coef) in enumerate(rows_ge):
        A[i, :N] = [-fn(R) for R in Rs]; A[i, N] = coef
    c = np.zeros(N + 1); c[N] = -1
    Aeq = np.ones((1, N + 1)); Aeq[0, N] = 0
    res = linprog(c, A_ub=A, b_ub=np.zeros(len(rows_ge)), A_eq=Aeq, b_eq=[1.0],
                  bounds=[(0, None)] * N + [(None, None)], method='highs')
    return -res.fun if res.status == 0 else -1.0

def circ(n, js):
    return sorted({(min(i, (i + j) % n), max(i, (i + j) % n)) for i in range(n) for j in js})

GR = {'K5': (5, circ(5, [1, 2])), 'octa': (6, circ(6, [1, 2])), 'C7sq': (7, circ(7, [1, 2])),
      'C8sq': (8, circ(8, [1, 2])), 'K44': (8, sorted((i, 4 + j) for i in range(4) for j in range(4))),
      'C8_13': (8, circ(8, [1, 3])), 'C9sq': (9, circ(9, [1, 2]))}

if __name__ == "__main__" and sys.argv[1] == "A":
    for L in range(1, 6):
        # K4 on 0..3 ; path vertices 4..4+L ; e1=(0,4), e2=(1,4) ; e3=(2,4+L), e4=(3,4+L) ; doubled edges (4+i,5+i)
        n = 5 + L
        edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 4), (1, 4), (2, 4 + L), (3, 4 + L)]
        for i in range(L): edges += [(4 + i, 5 + i), (4 + i, 5 + i)]
        Rs = removable_systems(n, edges); m = len(edges)
        e1, e2 = 6, 7
        # minimise cross mass subject to marginals >= 1/3
        N = len(Rs); A = np.zeros((m, N)); 
        for f in range(m): A[f] = [-((R >> f) & 1) for R in Rs]
        c = np.array([1.0 if ((R >> e1) & 1) + ((R >> e2) & 1) == 1 else 0.0 for R in Rs])
        res = linprog(c, A_ub=A, b_ub=-np.ones(m) / 3, A_eq=np.ones((1, N)), b_eq=[1.0], bounds=[(0, None)] * N, method='highs')
        print(f"L={L} n={n} |Rs|={N} status={res.status} min cross mass at outer cut = {res.fun:.6f}   (2/3 - 2/(3L) = {2/3-2/(3*L):.6f})", flush=True)
elif __name__ == "__main__":
    name = sys.argv[2]; n, edges = GR[name]; m = len(edges); st = star(n, edges)
    assert all(len(s) == 4 for s in st)
    Rs_all = removable_systems(n, edges)
    r = 0
    pats = [()] + list(itertools.combinations(st[r], 2))
    pairings = lambda s: [((s[0], s[1]), (s[2], s[3])), ((s[0], s[2]), (s[1], s[3])), ((s[0], s[3]), (s[1], s[2]))]
    others = [w for w in range(n) if w != r]
    nonroot = [f for f in range(m) if f not in st[r]]
    maxmarks = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    import random; rng = random.Random(1)
    allmarks = list(itertools.product(range(3), repeat=len(others)))
    if len(allmarks) > maxmarks: allmarks = rng.sample(allmarks, maxmarks)
    print(f"{name}: n={n} |R|={len(Rs_all)} root={r} mark assignments tested={len(allmarks)}")
    for pi in pats:
        mask = sum(1 << f for f in pi); smask = sum(1 << f for f in st[r])
        Rs = [R for R in Rs_all if R & smask == mask]
        if not pi: Rs = [R for R in Rs if connected_minus(n, edges, R, r)]
        # unmarked value
        base = [((lambda R, f=f: (R >> f) & 1), 1.0) for f in nonroot]
        p0 = solve(base, Rs)
        worst = 9; worstmk = None; nfail = 0
        for mk in allmarks:
            rows = list(base)
            for w, k in zip(others, mk):
                M = pairings(st[w])[k]
                par = {sum(1 << f for f in pr) for pr in M}
                wmask = sum(1 << f for f in st[w])
                rows.append(((lambda R, wmask=wmask, par=par: 0 if (R & wmask) == 0 or (R & wmask) in par else 1), 2.0))
            p = solve(rows, Rs)
            if p < 1/3 - 1e-7: nfail += 1
            if p < worst: worst, worstmk = p, mk
        print(f"  pattern {[edges[f] for f in pi]}: |R|={len(Rs)} unmarked p*={p0:.4f}  worst marked p*={worst:.4f} fails={nfail}/{len(allmarks)} worst marks={worstmk}", flush=True)
