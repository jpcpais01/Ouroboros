"""CRAFTSMAN T016: exact q(G) and CB(G) of the INTUITIONIST (T012, Lemma U / Conjecture Q).

G 4-regular 4-edge-connected multigraph.  For a spanning tree T, K = G - T the cotree, and a 4-cut S:
   t_S = |T cap delta(S)|,  beta_S = number of bridges of K in delta(S).
   q(G)  = max over laws on spanning trees of  min_S ( 1 - E[t_S + beta_S]/4 )      (all 4-cuts S, singletons included)
   CB(G) = min over laws on cotree-bridgeless trees of  max over edge copies of Pr[copy in T]   (CB holds iff <= 1/2)
Conjecture Q: q(G) >= 1/2.   Ceiling (proven T012): q(G) <= 1/2 + 1/(2n).

Method: ALL spanning trees of the underlying simple graph are enumerated (t and beta only depend on the simple tree:
a doubled edge not in T leaves a digon in K, never a bridge; a doubled edge in T leaves one copy in K).
LP solved in floats and certified exactly by rational primal + dual rounding (craftsman_T011_core.certify_maxmin):
LB == UB as Fractions is a proof of the value (given the enumeration).
"""
import sys, itertools, time
from fractions import Fraction as Fr
import numpy as np
from craftsman_T011_core import certify_maxmin, envelope

U = np.uint64


def popcount(a):
    a = a.astype(U); c = np.zeros(a.shape, dtype=np.int64)
    while True:
        nz = a != 0
        if not nz.any():
            return c
        c += (a & U(1)).astype(np.int64); a = a >> U(1)


def simple(E):
    d = {}
    for (u, v) in E:
        k = (min(u, v), max(u, v)); d[k] = d.get(k, 0) + 1
    SE = sorted(d); return SE, [d[k] for k in SE]


def four_cuts(n, SE, mult):
    S = np.arange(1, 1 << (n - 1), dtype=np.int64)
    em = np.zeros(len(S), dtype=U); sz = np.zeros(len(S), dtype=np.int64)
    for k, (u, v) in enumerate(SE):
        b = ((S >> u) ^ (S >> v)) & 1
        em |= (b.astype(U) << U(k)); sz += b * mult[k]
    assert sz.min() >= 4, "not 4-edge-connected"
    return S[sz == 4], em[sz == 4]


def reach_from(n, SE, present, start, skip=None):
    """present[j]: boolean array (one entry per configuration) saying edge j is available.  Returns vertex bitmask reached."""
    N = len(present[0])
    reach = np.full(N, 1 << start, dtype=np.int64)
    while True:
        old = reach.copy()
        for j, (a, b) in enumerate(SE):
            if j == skip:
                continue
            touch = present[j] & ((((reach >> a) | (reach >> b)) & 1) == 1)
            reach[touch] |= (1 << a) | (1 << b)
        if np.array_equal(old, reach):
            return reach


def spanning_trees(n, SE):
    ms = len(SE)
    combos = np.array(list(itertools.combinations(range(ms), n - 1)), dtype=np.int64)
    masks = np.zeros(len(combos), dtype=U)
    for c in range(n - 1):
        masks |= (U(1) << combos[:, c].astype(U))
    present = [((masks >> U(j)) & U(1)) == 1 for j in range(ms)]
    r = reach_from(n, SE, present, 0)
    return masks[r == (1 << n) - 1]


def bridges(n, SE, mult, T):
    """bitmask (over simple edges) of the bridges of the cotree K = G - T, for every tree in the array T"""
    ms = len(SE)
    inT = [((T >> U(j)) & U(1)) == 1 for j in range(ms)]
    copies = [mult[j] - inT[j].astype(np.int64) for j in range(ms)]
    presK = [copies[j] >= 1 for j in range(ms)]
    B = np.zeros(len(T), dtype=U)
    for k, (u, v) in enumerate(SE):
        sel = np.nonzero(copies[k] == 1)[0]
        if len(sel) == 0:
            continue
        r = reach_from(n, SE, [p[sel] for p in presK], u, skip=k)
        isb = ((r >> v) & 1) == 0
        B[sel[isb]] |= (U(1) << U(k))
    return B


def q_and_cb(n, E, want_cb=True):
    SE, mult = simple(E)
    S, em = four_cuts(n, SE, mult)
    T = spanning_trees(n, SE)
    B = bridges(n, SE, mult, T)
    a = popcount(T[None, :] & em[:, None]) + popcount(B[None, :] & em[:, None])      # cuts x trees
    assert a.max() <= 4
    A = np.unique(4 - a, axis=1)
    LB, UB, muc, wc = certify_maxmin(A)
    out = dict(n=n, ntrees=len(T), ncuts=len(S), ncols=A.shape[1], q=(LB / 4, UB / 4), nbridgeless=int((B == 0).sum()),
               wc=wc, S=S)
    if want_cb:
        T0 = T[B == 0]
        if len(T0) == 0:
            out['cb'] = None
        else:
            M = np.array([2 - (2 // mult[k]) * ((T0 >> U(k)) & U(1)).astype(np.int64) for k in range(len(SE))])
            M = np.unique(M, axis=1)
            l2, u2, _, _ = certify_maxmin(M)
            out['cb'] = ((2 - u2) / 2, (2 - l2) / 2)           # bracket for min max marginal
    return out


def fmt(br):
    if br is None:
        return "none (no cotree-bridgeless tree)"
    lo, hi = br
    return str(lo) if lo == hi else f"[{lo}, {hi}]"


def trunc_tetra(sub):
    """truncated tetrahedron: 4 triangles (vertex (i,j), i != j, in triangle i), matching edge (i,j)-(j,i) DOUBLED and
    subdivided by `sub[pair]` inner vertices.  With every matching edge subdivided at least once the graph is non-traceable."""
    idx = {}
    for i in range(4):
        for j in range(4):
            if i != j:
                idx[(i, j)] = len(idx)
    E = []
    for i in range(4):
        o = [j for j in range(4) if j != i]
        for a, b in itertools.combinations(o, 2):
            E.append((idx[(i, a)], idx[(i, b)]))
    nxt = 12
    for t, (i, j) in enumerate(itertools.combinations(range(4), 2)):
        chain = [idx[(i, j)]] + list(range(nxt, nxt + sub[t])) + [idx[(j, i)]]; nxt += sub[t]
        for u, v in zip(chain, chain[1:]):
            E += [(min(u, v), max(u, v))] * 2
    return nxt, E


def traceable(n, E):
    SE, _ = simple(E)
    adj = [[] for _ in range(n)]
    for u, v in SE:
        adj[u].append(v); adj[v].append(u)
    sys.setrecursionlimit(10000)

    def dfs(v, seen, cnt):
        if cnt == n:
            return True
        for w in adj[v]:
            if not (seen >> w) & 1:
                if dfs(w, seen | (1 << w), cnt + 1):
                    return True
        return False
    return any(dfs(s, 1 << s, 1) for s in range(n))


if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'envelope':
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        for n in range(lo, hi + 1):
            for a in range(0, n):
                for b in range(a, n):
                    c = n - 6 - a - b
                    if c < b:
                        continue
                    nn, E = envelope(a, b, c)
                    r = q_and_cb(nn, E)
                    ql, qu = r['q']
                    print(f"E({a},{b},{c}) n={nn}: trees {r['ntrees']} (bridgeless cotree: {r['nbridgeless']}), 4-cuts {r['ncuts']}: "
                          f"q = {fmt(r['q'])} = {float(ql):.5f}  [ceiling {Fr(1,2)+Fr(1,2*nn)}; q-1/2 = {ql-Fr(1,2)}]  CB = {fmt(r['cb'])}", flush=True)
    elif mode == 'cv':
        from craftsman_T011_cv_hunt import matchings, canon, graph
        from collections import Counter
        for N in [int(v) for v in sys.argv[2:]]:
            classes = sorted(set(canon(p, N) for p in matchings(N)))
            hist = Counter(); cbh = Counter(); worst = None; n4 = 0
            for p in classes:
                E = graph(p, N)
                try:
                    r = q_and_cb(N, E)
                except AssertionError:
                    continue
                n4 += 1
                ql, qu = r['q']
                assert ql == qu, (p, ql, qu)
                hist[ql] += 1; cbh[fmt(r['cb'])] += 1
                if worst is None or ql < worst[0]:
                    worst = (ql, p, fmt(r['cb']))
            print(f"CV class N={N}: {n4} four-edge-connected classes [{time.time()-t0:.0f}s]")
            print(f"   q histogram: " + ", ".join(f"{k}: {v}" for k, v in sorted(hist.items())) + f"   (ceiling {Fr(1,2)+Fr(1,2*N)})")
            print(f"   min q = {worst[0]} at {worst[1]} (CB there: {worst[2]})")
            print(f"   CB histogram: " + ", ".join(f"{k}: {v}" for k, v in sorted(cbh.items())), flush=True)
    elif mode == 'tetra':
        for sub in ((0,) * 6, (1, 0, 0, 0, 0, 0), (1, 1, 0, 0, 0, 0), (1, 0, 0, 0, 0, 1), (1, 1, 1, 0, 0, 0), (1, 1, 0, 1, 0, 0),
                    (1, 1, 1, 1, 0, 0), (1, 1, 1, 1, 1, 0), (1,) * 6):
            n, E = trunc_tetra(sub)
            tr = traceable(n, E)
            r = q_and_cb(n, E)
            ql, qu = r['q']
            print(f"truncated tetrahedron, doubled matching subdivided {sub}: n={n}, traceable: {tr}, trees {r['ntrees']} "
                  f"(bridgeless cotree: {r['nbridgeless']}), 4-cuts {r['ncuts']}: q = {fmt(r['q'])} = {float(ql):.5f} "
                  f"[ceiling {Fr(1,2)+Fr(1,2*n)}; q-1/2 = {ql-Fr(1,2)}]  CB = {fmt(r['cb'])}  [{time.time()-t0:.0f}s]", flush=True)
            if ql == qu and ql < Fr(1, 2):
                wi, sw = r['wc']
                print("   dual certificate (weights on 4-cuts, vertex sets):",
                      [(bin(int(S))[2:], int(w)) for S, w in zip(r['S'], wi) if w], "/", sw)
