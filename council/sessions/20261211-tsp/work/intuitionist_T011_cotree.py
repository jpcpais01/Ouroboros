"""INTUITIONIST T011: 'Christofides inside 2x' = spanning tree T + UNIFORM random odd(T)-join inside the cotree K=G-T
(equivalently R uniform in the cycle space of K).
Checks, exactly (brute force), for every spanning tree T and every 4-cut S:
   E[|F cap delta(S)|  | T] = 2 + t/2 + beta/2,   P[S hit | T] = 1 - 2^{-r}
 t = |T cap delta(S)|, beta = # bridges of K in delta(S), r = rank of cycle space of K restricted to delta(S).
Then q(G) = max over tree distributions of min over 4-cuts of E[1-2^{-r}]  (LP), compared with p*(G) and with 1/2+1/(2n).
"""
import sys, itertools
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, '.')
from intuitionist_T00X_cycle_removal import edges_from_mult, connected, cuts, pstar, all_mult

def comp_labels(n, E, mask):
    lab = list(range(n))
    def f(v):
        while lab[v] != v:
            lab[v] = lab[lab[v]]; v = lab[v]
        return v
    for k, (i, j) in enumerate(E):
        if mask >> k & 1:
            lab[f(i)] = f(j)
    return [f(v) for v in range(n)]

def cyc_basis(n, E, Kmask):
    """basis of the cycle space of the subgraph Kmask (edge masks)"""
    parent = {}; basis = []
    adj = {v: [] for v in range(n)}
    for k, (i, j) in enumerate(E):
        if Kmask >> k & 1:
            adj[i].append((j, k)); adj[j].append((i, k))
    intree = set(); root = {}
    for s in range(n):
        if s in parent: continue
        parent[s] = (None, None); order = [s]
        for v in order:
            for (w, k) in adj[v]:
                if w not in parent:
                    parent[w] = (v, k); order.append(w); intree.add(k)
    def up(v):
        mk = 0
        while parent[v][0] is not None:
            mk ^= 1 << parent[v][1]; v = parent[v][0]
        return mk
    for k, (i, j) in enumerate(E):
        if (Kmask >> k & 1) and k not in intree:
            basis.append((1 << k) ^ up(i) ^ up(j))
    return basis

def gf2rank(vecs):
    vecs = [v for v in vecs if v]; r = 0
    while vecs:
        p = vecs.pop(); r += 1; hb = p.bit_length() - 1
        vecs = [v ^ p if v >> hb & 1 else v for v in vecs]
        vecs = [v for v in vecs if v]
    return r

def analyse(n, E, verify=False):
    m = len(E); full = (1 << m) - 1
    C = cuts(n, E)
    if min(c[2] for c in C) < 4: return None
    tight = [c for c in C if c[2] == 4]
    rows = []; maxdev = 0.0; hp = 0
    for comb in itertools.combinations(range(m), n - 1):
        T = sum(1 << k for k in comb)
        if not connected(n, E, T): continue
        K = full ^ T; B = cyc_basis(n, E, K)
        nonbridge = 0
        for b in B: nonbridge |= b
        bridges = K & ~nonbridge
        row = []
        if verify:
            elems = [0]
            for b in B: elems += [e ^ b for e in elems]
        for (_, em, _) in tight:
            t = bin(T & em).count('1'); beta = bin(bridges & em).count('1')
            r = gf2rank([b & em for b in B])
            row.append(1 - 2.0 ** (-r))
            if verify:
                ex = sum(4 - bin(R & em).count('1') for R in elems) / len(elems)   # E|F cap delta|
                hit = sum(1 for R in elems if R & em) / len(elems)
                maxdev = max(maxdev, abs(ex - (2 + t / 2 + beta / 2)), abs(hit - (1 - 2.0 ** (-r))))
        degs = [0] * n
        for k in comb:
            degs[E[k][0]] += 1; degs[E[k][1]] += 1
        if max(degs) <= 2: hp += 1
        rows.append(row)
    P = np.array(rows).T; k = P.shape[1]
    A = np.hstack([-P, np.ones((P.shape[0], 1))]); b = np.zeros(P.shape[0])
    Aeq = np.hstack([np.ones((1, k)), np.zeros((1, 1))])
    c = np.zeros(k + 1); c[-1] = -1
    res = linprog(c, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * k + [(None, None)], method='highs')
    return -res.fun, k, hp, maxdev, len(tight)

def envelope(kk):
    # two triangles joined by three doubled paths with kk inner vertices
    n = 6 + 3 * kk; M = [[0] * n for _ in range(n)]
    def add(a, b, mlt):
        M[a][b] += mlt; M[b][a] += mlt
    for (a, b) in [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]: add(a, b, 1)
    nxt = 6
    for i in range(3):
        prev = i
        for _ in range(kk):
            add(prev, nxt, 2); prev = nxt; nxt += 1
        add(prev, 3 + i, 2)
    return n, M

if __name__ == '__main__':
    named = {}
    n, M = envelope(0); named['prism E_0'] = (n, M)
    n, M = envelope(1); named['E_1 (n=9)'] = (n, M)
    K5 = [[0 if i == j else 1 for j in range(5)] for i in range(5)]; named['K5'] = (5, K5)
    for name, (n, M) in named.items():
        E = edges_from_mult(M)
        q, ntrees, hp, dev, nt = analyse(n, E, verify=(n <= 6))
        ps = pstar(n, E)[0]
        print(f"{name}: n={n} trees={ntrees} ham.paths={hp} tight={nt}  q={q:.6f}  1/2+1/(2n)={0.5+0.5/n:.6f}  p*={ps:.6f}  formula maxdev={dev:.1e}")
    for n in range(3, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 7):
        out = []
        for M in all_mult(n):
            E = edges_from_mult(M); r = analyse(n, E, verify=(n <= 6))
            if r is None: continue
            out.append((r[0], r[2], r[3], pstar(n, E)[0]))
        qs = sorted(o[0] for o in out)
        print(f"n={n}: {len(out)} graphs; q min={qs[0]:.6f} max={qs[-1]:.6f} (bound {0.5+0.5/n:.6f}); "
              f"#with q<1/2: {sum(1 for o in out if o[0] < 0.5-1e-9)}; #without Ham. path tree: {sum(1 for o in out if o[1]==0)}; "
              f"max formula dev={max(o[2] for o in out):.1e}; min p*={min(o[3] for o in out):.6f}")
        print("   sorted q:", [round(x, 4) for x in qs])
