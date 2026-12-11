"""SKEPTIC T020, part G2: compactified R and rho_inf on half-integral cores whose 1/2-edges form ANY 2-factor (triangles
included), D = all 1-edges, every 1-path infinitely long.  Tours enumerated by parity class (cycle space) x doubled sets.
Float LPs (HiGHS).  Cores: all (2-factor type, matching) for N=6,8 (and 10 with a time limit), deduplicated up to
isomorphism (networkx is_isomorphic with edge values); plus the truncated tetrahedron (N=12).
Usage: python3 -I skeptic_T020_coreR.py [maxN] [seconds for N=10]"""
import sys, itertools, time
from fractions import Fraction as Fr
import numpy as np
import networkx as nx
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from skeptic_T020_audit import compact_R, core_lp, lp_min_t


def all_tours2(n, edges):
    m = len(edges)
    # cycle space basis from a BFS tree
    adj = {v: [] for v in range(n)}
    for k, (u, v) in enumerate(edges):
        adj[u].append((v, k)); adj[v].append((u, k))
    par = {0: (None, None)}; order = [0]
    for a in order:
        for b, k in adj[a]:
            if b not in par:
                par[b] = (a, k); order.append(b)
    assert len(par) == n
    tree = {k for _, k in par.values() if k is not None}
    def path(v):
        s = 0
        while par[v][0] is not None:
            s ^= 1 << par[v][1]; v = par[v][0]
        return s
    basis = [(1 << k) ^ path(u) ^ path(v) for k, (u, v) in enumerate(edges) if k not in tree]
    out = []
    for sel in range(1 << len(basis)):
        O = 0
        for i, b in enumerate(basis):
            if (sel >> i) & 1:
                O ^= b
        ev = [k for k in range(m) if not (O >> k) & 1]
        subs = np.arange(1 << len(ev), dtype=np.int64)
        pres = np.full(len(subs), O, dtype=np.int64)
        for i, k in enumerate(ev):
            pres |= ((subs >> i) & 1) << k
        reach = np.ones(len(subs), dtype=np.int64)
        while True:
            old = reach.copy()
            for k, (u, v) in enumerate(edges):
                t = (((pres >> k) & 1) == 1) & ((((reach >> u) | (reach >> v)) & 1) == 1)
                reach[t] |= (1 << u) | (1 << v)
            if np.array_equal(old, reach):
                break
        good = pres[reach == (1 << n) - 1]; gs = subs[reach == (1 << n) - 1]
        for p_, s_ in zip(good, gs):
            F = [0] * m
            for k in range(m):
                if (O >> k) & 1:
                    F[k] = 1
            for i, k in enumerate(ev):
                if (int(s_) >> i) & 1:
                    F[k] = 2
            out.append(tuple(F))
    return out


def partitions(N, lo=3):
    def rec(rem, mx):
        if rem == 0:
            yield []
        for p in range(min(rem, mx), lo - 1, -1):
            if rem - p == 0 or rem - p >= lo:
                for r in rec(rem - p, p):
                    yield [p] + r
    return list(rec(N, N))


def cores(N):
    seen = {}
    for part in partitions(N):
        C = []; s = 0
        for L in part:
            C += [(s + i, s + (i + 1) % L) for i in range(L)]; s += L
        Cset = {frozenset(e) for e in C}
        def rec(free, M):
            if not free:
                yield list(M); return
            i = free[0]
            for j in free[1:]:
                if frozenset((i, j)) not in Cset:
                    yield from rec([t for t in free if t not in (i, j)], M + [(i, j)])
        for M in rec(list(range(N)), []):
            edges = [(min(e), max(e)) for e in C] + M
            x = [Fr(1, 2)] * N + [Fr(1)] * len(M)
            if min(sum(float(x[k]) for k, (u, v) in enumerate(edges) if ((S >> u) & 1) != ((S >> v) & 1))
                   for S in range(1, 1 << (N - 1))) < 2 - 1e-9:
                continue
            G = nx.Graph()
            for k, (u, v) in enumerate(edges):
                G.add_edge(u, v, w=str(x[k]))
            h = nx.weisfeiler_lehman_graph_hash(G, edge_attr='w', iterations=4)
            if any(nx.is_isomorphic(G, G2, edge_match=lambda a, b: a['w'] == b['w']) for G2 in seen.get(h, [])):
                continue
            seen.setdefault(h, []).append(G)
            yield tuple(part), edges, x, list(range(N, N + len(M)))


def test(name, N, edges, x, D, roots=None):
    T = all_tours2(N, edges)
    rinf = core_lp(N, edges, x, D, {e: float('inf') for e in D}, T)
    rcv = lp_min_t(np.array(T, dtype=float).T, [float(v) for v in x])
    res = {}
    for mu in (Fr(1, 2), Fr(2, 3)):
        r = compact_R(N, edges, x, D, mu, T)
        if roots is not None:
            r = [t for t in r if (t[0] in roots) or (isinstance(t[0], tuple))]
        res[mu] = max((v if v is not None else 9.0) for _, _, v in r)
        bad = [t for t in r if t[2] is None or t[2] > 2 / (2 - float(mu)) + 1e-7]
        if bad:
            print(f"   !!! {name}: compactified R violated at mu={mu}: {bad[:6]}", flush=True)
    print(f"   {name}: {len(T)} tours; rho_CV(core) = {rcv:.6f}; rho_inf = {rinf:.6f}; compactified t*: mu=1/2: {res[Fr(1,2)]:.6f} (4/3), "
          f"mu=2/3: {res[Fr(2,3)]:.6f} (3/2)", flush=True)
    return rinf, res


if __name__ == '__main__':
    maxN = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 120
    for N in range(6, maxN + 1, 2):
        t0 = time.time(); k = 0; mx = 0; mxR = {Fr(1, 2): 0, Fr(2, 3): 0}
        for part, edges, x, D in cores(N):
            if time.time() - t0 > tl:
                print("   (time limit)"); break
            rinf, res = test(f"N={N} 2-factor {part} M={edges[N:]}", N, edges, x, D); k += 1
            mx = max(mx, rinf)
            for mu in mxR:
                mxR[mu] = max(mxR[mu], res[mu])
        print(f"N={N}: {k} cores; max rho_inf = {mx:.6f}; max compactified t*: {mxR[Fr(1,2)]:.6f} / {mxR[Fr(2,3)]:.6f} [{time.time()-t0:.0f}s]", flush=True)
    if maxN >= 12:
        # truncated tetrahedron: triangles {3i,3i+1,3i+2}; M joins the six pairs of triangles
        C = []
        for i in range(4):
            C += [(3 * i, 3 * i + 1), (3 * i + 1, 3 * i + 2), (3 * i, 3 * i + 2)]
        slot = {i: [j for j in range(4) if j != i] for i in range(4)}
        M = [(3 * i + slot[i].index(j), 3 * j + slot[j].index(i)) for i in range(4) for j in range(i + 1, 4)]
        edges = C + M; x = [Fr(1, 2)] * 12 + [Fr(1)] * 6
        test("truncated tetrahedron N=12 (root 0 and mid-paths only; vertex-transitive)", 12, edges, x, list(range(12, 18)), roots={0})
