"""INTUITIONIST opening idea: 'cycle-removal form' of half-integral TSP.
G = 2x : 4-regular, 4-edge-connected loopless multigraph (multiplicity <= 2).
R = even subgraph of G (element of the cycle space) with G-R connected spanning.
F = G-R is then a connected Eulerian spanning sub-multigraph of 2x, and it crosses a
4-cut delta(S) exactly twice iff R meets delta(S) (else 4 times).
p*(G) = max over distributions on valid R of min over ALL 4-cuts S of Pr[R meets delta(S)].
Then: sup over costs c for which x=G/2 is HK-optimal of (cheapest such F)/c(x) = 2 - p*(G).
p* = 1/2 <-> 3/2 ; p* = 2/3 <-> 4/3.
Usage: python3 intuitionist_T00X_cycle_removal.py [nmax_exhaustive] [nmax_random] [samples]
"""
import sys, itertools, random
import numpy as np
from scipy.optimize import linprog

def edges_from_mult(M):
    n = len(M); E = []
    for i in range(n):
        for j in range(i+1, n):
            E += [(i, j)] * M[i][j]
    return E

def connected(n, E, mask):
    adj = [0]*n
    for k, (i, j) in enumerate(E):
        if mask >> k & 1:
            adj[i] |= 1 << j; adj[j] |= 1 << i
    seen = 1; stack = [0]
    while stack:
        v = stack.pop(); nb = adj[v] & ~seen
        seen |= nb
        while nb:
            b = nb & -nb; stack.append(b.bit_length()-1); nb ^= b
    return seen == (1 << n) - 1

def cuts(n, E):
    """all S (bitmask, not containing vertex n-1, nonempty) with |delta(S)|; returns list of (S, edgemask, size)"""
    out = []
    for S in range(1, 1 << (n-1)):
        em = 0
        for k, (i, j) in enumerate(E):
            if (S >> i & 1) != (S >> j & 1):
                em |= 1 << k
        out.append((S, em, bin(em).count('1')))
    return out

def cycle_space(n, E):
    # spanning tree by BFS, fundamental cycles as edge masks
    m = len(E); parent = {0: (None, None)}; order = [0]; intree = set()
    adj = {v: [] for v in range(n)}
    for k, (i, j) in enumerate(E):
        adj[i].append((j, k)); adj[j].append((i, k))
    for v in order:
        for (w, k) in adj[v]:
            if w not in parent:
                parent[w] = (v, k); order.append(w); intree.add(k)
    def path_to_root(v):
        mk = 0
        while parent[v][0] is not None:
            mk ^= 1 << parent[v][1]; v = parent[v][0]
        return mk
    basis = []
    for k, (i, j) in enumerate(E):
        if k not in intree:
            basis.append((1 << k) ^ path_to_root(i) ^ path_to_root(j))
    elems = [0]
    for b in basis:
        elems += [e ^ b for e in elems]
    return elems

def pstar(n, E, return_sol=False):
    m = len(E); full = (1 << m) - 1
    C = cuts(n, E)
    if min(c[2] for c in C) < 4:
        return None
    tight = [c for c in C if c[2] == 4]
    Rs = [R for R in cycle_space(n, E) if connected(n, E, full ^ R)]
    # keep only inclusion-maximal hit patterns (dedupe by pattern)
    pats = {}
    for R in Rs:
        pat = tuple(1 if (R & em) else 0 for (_, em, _) in tight)
        pats.setdefault(pat, R)
    P = np.array(list(pats.keys()), dtype=float).T  # cuts x patterns
    k = P.shape[1]
    # maximize p: variables (lam_1..lam_k, p); -P lam + p <= 0 ; sum lam = 1
    A = np.hstack([-P, np.ones((P.shape[0], 1))]); b = np.zeros(P.shape[0])
    Aeq = np.hstack([np.ones((1, k)), np.zeros((1, 1))]); beq = [1.0]
    c = np.zeros(k+1); c[-1] = -1
    res = linprog(c, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq, bounds=[(0, None)]*k + [(None, None)], method='highs')
    if return_sol:
        return -res.fun, tight, list(pats.values()), res
    return -res.fun, len(tight), len(Rs)

def canon_key(n, M):
    # complete canonical form by brute force over vertex orders compatible with a WL colouring (n <= 8)
    col = [tuple(sorted(M[i])) for i in range(n)]
    for _ in range(3):
        col = [(col[i], tuple(sorted((M[i][j], col[j]) for j in range(n) if M[i][j]))) for i in range(n)]
    ranks = {c: r for r, c in enumerate(sorted(set(map(repr, col))))}
    cls = {}
    for v in range(n):
        cls.setdefault(ranks[repr(col[v])], []).append(v)
    groups = [cls[r] for r in sorted(cls)]
    best = None
    for perm in itertools.product(*[itertools.permutations(g) for g in groups]):
        order = [v for g in perm for v in g]
        key = tuple(M[order[i]][order[j]] for i in range(n) for j in range(i+1, n))
        if best is None or key < best: best = key
    return (tuple(len(g) for g in groups), best)

def all_mult(n):
    """all labelled 4-regular loopless multigraphs with multiplicity<=2 (backtracking), deduped by invariant"""
    seen = {}
    M = [[0]*n for _ in range(n)]
    deg = [0]*n
    pairs = [(i, j) for i in range(n) for j in range(i+1, n)]
    def rec(idx):
        if idx == len(pairs):
            if all(d == 4 for d in deg):
                key = canon_key(n, M)
                if key not in seen:
                    seen[key] = [row[:] for row in M]
            return
        i, j = pairs[idx]
        # prune: vertex i must be completable
        if j == i+1 and i > 0 and deg[i-1] != 4:
            return
        rem = 2 * (n - 1 - j)  # max additional for i after this pair
        for mlt in (0, 1, 2):
            if deg[i] + mlt > 4 or deg[j] + mlt > 4: break
            if deg[i] + mlt + rem < 4: continue
            M[i][j] = M[j][i] = mlt; deg[i] += mlt; deg[j] += mlt
            rec(idx+1)
            deg[i] -= mlt; deg[j] -= mlt; M[i][j] = M[j][i] = 0
    rec(0)
    return list(seen.values())

def random_mult(n, rng):
    while True:
        stubs = [v for v in range(n) for _ in range(4)]
        rng.shuffle(stubs)
        M = [[0]*n for _ in range(n)]; ok = True
        for a in range(0, 4*n, 2):
            i, j = stubs[a], stubs[a+1]
            if i == j or M[i][j] >= 2: ok = False; break
            M[i][j] += 1; M[j][i] += 1
        if ok: return M

if __name__ == '__main__':
    nex = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    nrand = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    samples = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    for n in range(3, nex+1):
        Gs = all_mult(n); vals = []
        for M in Gs:
            E = edges_from_mult(M); r = pstar(n, E)
            if r is not None: vals.append((r[0], M, r[1]))
        vals.sort(key=lambda t: t[0])
        print(f"n={n}: {len(Gs)} invariant classes, {len(vals)} are 4-edge-connected; min p* = {vals[0][0]:.6f}, "
              f"distribution of p*: {sorted(set(round(v[0],4) for v in vals))[:12]}")
        print("   argmin multiplicity matrix:", vals[0][1], " #tight cuts:", vals[0][2])
    rng = random.Random(1)
    for n in range(nex+1, nrand+1):
        vals = []; seen = set()
        for _ in range(samples):
            M = random_mult(n, rng); key = canon_key(n, M)
            if key in seen: continue
            seen.add(key)
            E = edges_from_mult(M); r = pstar(n, E)
            if r is not None: vals.append((r[0], M, r[1]))
        vals.sort(key=lambda t: t[0])
        print(f"n={n} (random, {len(vals)} 4-ec classes): min p* = {vals[0][0]:.6f}; lowest values {[round(v[0],4) for v in vals[:6]]}")
        print("   argmin:", vals[0][1], " #tight cuts:", vals[0][2])
