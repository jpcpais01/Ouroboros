#!/usr/bin/env python3
"""HERETIC T011: is ECR2' (a,b in no common 4-cut => ECR2(G;a,b) at 1/3) false on chain expansions?
Step 1: K5, root 0, pattern {01,02} (= ECR2 on G_w = K5-0+{a=12new, b=34new}); marks in {0,1,2,3=unmarked}^4; list failing
        mark sets with fewest marked vertices (limit L->infinity LP).
Step 2: finite expansion with chain length L of such a mark set: exact ECR2 LP value and common-4-cut test."""
import sys, itertools, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from heretic_idea_removal import removable_systems, is_4ec
from scipy.optimize import linprog
def lp2(m, Rs, a, b):
    Rs = [R for R in Rs if (R >> a) & 1 and not (R >> b) & 1]
    if not Rs: return -1.0
    rows = [f for f in range(m) if f not in (a, b)]
    A = np.zeros((len(rows), len(Rs) + 1))
    for r, f in enumerate(rows):
        A[r, :len(Rs)] = [-((R >> f) & 1) for R in Rs]
    A[:, -1] = 1.0
    c = np.zeros(len(Rs) + 1); c[-1] = -1.0
    Aeq = np.ones((1, len(Rs) + 1)); Aeq[0, -1] = 0
    res = linprog(c, A_ub=A, b_ub=np.zeros(len(rows)), A_eq=Aeq, b_eq=[1.0],
                  bounds=[(0, None)] * len(Rs) + [(None, None)], method='highs')
    return -res.fun if res.status == 0 else -1.0
from heretic_T011_typed import GR, star, solve
n, edges = GR['K5']; m = len(edges); st = star(n, edges)
pairings = lambda s: [((s[0], s[1]), (s[2], s[3])), ((s[0], s[2]), (s[1], s[3])), ((s[0], s[3]), (s[1], s[2]))]
Rs_all = removable_systems(n, edges)
pi = (0, 1); mask = 3; smask = sum(1 << f for f in st[0])
Rs = [R for R in Rs_all if R & smask == mask]
nonroot = [f for f in range(m) if f not in st[0]]
res = []
for mk in itertools.product(range(4), repeat=4):
    rows = [((lambda R, f=f: (R >> f) & 1), 1.0) for f in nonroot]
    for w, k in zip(range(1, 5), mk):
        if k == 3: continue
        M = pairings(st[w])[k]; par = {sum(1 << f for f in pr) for pr in M}; wmask = sum(1 << f for f in st[w])
        rows.append(((lambda R, wmask=wmask, par=par: 0 if (R & wmask) == 0 or (R & wmask) in par else 1), 2.0))
    res.append((sum(k < 3 for k in mk), round(solve(rows, Rs), 4), mk))
fails = sorted(r for r in res if r[1] < 0.3333)
print("limit LP: failing mark sets by number of marked vertices:", {k: sum(1 for r in fails if r[0] == k) for k in range(5)})
print("smallest failures:", fails[:6])

def expand(mk, L):
    """G_w = K5 - 0 + a + b with vertex w (1..4) replaced by a doubled path w_0..w_L if marked; returns n, edges, ia, ib."""
    ids = {}; cnt = 0
    for w in range(1, 5):
        k = mk[w - 1]; ln = L if k < 3 else 0
        ids[w] = list(range(cnt, cnt + ln + 1)); cnt += ln + 1
    def end(w, f):       # which copy of w carries edge f
        k = mk[w - 1]
        if k == 3: return ids[w][0]
        M = pairings(st[w])[k]
        return ids[w][0] if f in M[0] else ids[w][-1]
    E = []
    # a: lifts of edges 01 (f=0) and 02 (f=1); b: 03 (f=2), 04 (f=3)
    E.append((end(1, 0), end(2, 1))); ia = 0
    E.append((end(3, 2), end(4, 3))); ib = 1
    for f in nonroot:
        u, v = edges[f]; E.append((end(u, f), end(v, f)))
    for w in range(1, 5):
        for i in range(len(ids[w]) - 1): E += [(ids[w][i], ids[w][i + 1])] * 2
    E = [(min(u, v), max(u, v)) for u, v in E]
    return cnt, E, ia, ib
def common4(n, edges, a, b):
    for mask in range(1, 1 << (n - 1)):
        c = 0; ha = hb = False
        for i, (u, v) in enumerate(edges):
            if ((mask >> u) & 1) != ((mask >> v) & 1):
                c += 1
                if c > 4: break
                if i == a: ha = True
                if i == b: hb = True
        if c == 4 and ha and hb: return True
    return False
for (_, plim, mk) in fails[:3]:
    for L in (1, 2, 3):
        N, E, ia, ib = expand(mk, L)
        if N > 14: continue
        deg = [0] * N
        for u, v in E: deg[u] += 1; deg[v] += 1
        assert all(d == 4 for d in deg) and is_4ec(N, E), (deg,)
        RsE = removable_systems(N, E)
        p = lp2(len(E), RsE, ia, ib)
        print(f"marks={mk} (limit p*={plim}) L={L}: n={N} |R|={len(RsE)} ECR2(G';a,b) = {p:.6f}  a,b in a common 4-cut: {common4(N, E, ia, ib)}  edges={E if p < 1/3-1e-7 and N <= 9 else ''}", flush=True)
print("--- longer chains, single marked vertex ---")
for mk in [(3, 3, 0, 3)]:
    for L in range(4, 11):
        N, E, ia, ib = expand(mk, L)
        assert is_4ec(N, E)
        RsE = removable_systems(N, E)
        p = lp2(len(E), RsE, ia, ib)
        c4 = common4(N, E, ia, ib) if N <= 13 else 'not run'
        print(f"marks={mk} L={L}: n={N} |R|={len(RsE)} ECR2(G';a,b) = {p:.6f}  common 4-cut: {c4}" + (f"\n   edges (a=E[0], b=E[1]): {E}" if p < 1/3 - 1e-7 and L <= 6 else ''), flush=True)
