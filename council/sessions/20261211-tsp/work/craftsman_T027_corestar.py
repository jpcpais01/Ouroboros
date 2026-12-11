"""CRAFTSMAN T027: exact certificates for (a) the HERETIC's chain-root value rho*(core,e) (T025) and his law
rho* = 1 + 1/k on odd cores, (b) rho_inf of the same cores (SKEPTIC's SK-4, T024), (c) compactified R(4/3), R(3/2) at the
core-vertex roots (SKEPTIC T024 §4), on cubic cores = 2-factor (x=1/2) + perfect matching M (x=1), ANY 2-factor
(non-Hamiltonian included: Petersen etc).  Every M-edge is an infinitely long 1-path.

(a) rho*(core,e): law on core tours, M-edges f != e with mult in {1,2}, e with mult in {1 (state X), 0 (state B-)};
    rows: 2*mult_h (half-edges), mult_f (f != e), 2 - [mult_e = 1] (chain e).      [HERETIC Prop. A]
(b) rho_inf: all M-edges mult in {1,2}, rows 2*mult_h, mult_f.                       [Subdivision Lemma at theta = 1]
(c) root u a core vertex, f0 its M-edge, datum d on delta(u) of mass mu: columns = core tours with deg(u) = 2, other
    M-edges in {1,2}, f0 in {0,1,2}; rows mult_e <= t (x-d)_e on every edge, plus the inner row of the root chain
    (1 if mult_f0 = 1 else 2) <= t.   R holds at (u,d) in every long subdivision iff t = 2/(2-mu).
k(core) := smallest odd number of M-edges leaving a union of half-cycles (None if there is none).
All values certified: rational law = rational dual (certify_minmax), or rational law at the cut bound (tstar_enum).
Usage: python3 craftsman_T027_corestar.py N [max seconds] [R]      (R: also run (c))
"""
import sys, os, time, itertools, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
import networkx as nx
from craftsman_T016_rroot import extreme_d, check_subtour
from craftsman_T020_rhoinf import certify_minmax
from craftsman_T027_htr import all_tours, mult_matrix, tstar_enum


def cubic_graphs(n, tries=6000):
    out = []
    for k in range(tries):
        G = nx.random_regular_graph(3, n, seed=1000 + k)
        if not nx.is_connected(G):
            continue
        if any(nx.is_isomorphic(G, H) for H in out):
            continue
        out.append(G)
    return out


def perfect_matchings(G):
    res = []

    def rec(rem, cur):
        if not rem:
            res.append(tuple(cur)); return
        v = rem[0]
        for w in G[v]:
            if w in rem:
                rec([a for a in rem if a not in (v, w)], cur + [(min(v, w), max(v, w))])
    rec(sorted(G.nodes()), []); return res


def kodd(n, M, C):
    comps = [set(c) for c in nx.connected_components(nx.Graph(C))]
    best = None
    for r in range(1, len(comps)):
        for sub in itertools.combinations(range(len(comps)), r):
            S = set().union(*[comps[i] for i in sub])
            k = sum(1 for (a, b) in M if (a in S) != (b in S))
            if k % 2 == 1 and (best is None or k < best):
                best = k
    return best, sorted(len(c) for c in comps)


def minmax(M):
    LB, UB = certify_minmax(np.unique(M, axis=0).T)[:2]
    return LB, UB


if __name__ == '__main__':
    N = int(sys.argv[1]); tlim = float(sys.argv[2]) if len(sys.argv) > 2 else 1e9; doR = len(sys.argv) > 3
    t0 = time.time(); tab = Counter(); tabinf = Counter(); bad = 0; ncores = 0; ninst = 0; viol = []; Rcnt = Counter(); stopped = False
    graphs = cubic_graphs(N)
    print(f"# N={N}: {len(graphs)} connected cubic graphs (random generation up to isomorphism)", flush=True)
    for gi, G in enumerate(graphs):
        G = nx.convert_node_labels_to_integers(G)
        E = sorted((min(a, b), max(a, b)) for a, b in G.edges())
        seen = []
        for M in perfect_matchings(G):
            if time.time() - t0 > tlim:
                stopped = True; break
            C = [e for e in E if e not in M]
            edges = list(M) + C; x = [Fr(1)] * len(M) + [Fr(1, 2)] * len(C); nM = len(M)
            if not check_subtour(N, edges, x):
                continue
            H = nx.Graph(); H.add_nodes_from(range(N))
            for e in E:
                H.add_edge(*e, w=(1 if e in M else 0))
            if any(nx.is_isomorphic(H, K, edge_match=lambda a, b: a['w'] == b['w']) for K in seen):
                continue
            seen.append(H); ncores += 1
            k, ctype = kodd(N, M, C)
            O, D = all_tours(N, edges); A = mult_matrix(O, D, len(edges)).astype(np.int64)
            Mcols = A[:, :nM]; scale = np.array([1] * nM + [2] * len(C), dtype=np.int64)
            # (b) rho_inf
            keep = (Mcols >= 1).all(axis=1)
            LB, UB = minmax(A[keep] * scale[None, :])
            if LB != UB:
                bad += 1
            tabinf[(k, UB, len(ctype) > 1)] += 1
            if UB > Fr(4, 3) or (UB == Fr(4, 3)) != (k == 3):
                viol.append(('SK-4', gi, M, str(UB), k))
            # (a) rho*(core, e)
            for j in range(nM):
                others = [i for i in range(nM) if i != j]
                keep = (Mcols[:, others] >= 1).all(axis=1) & (Mcols[:, j] <= 1)
                B = A[keep] * scale[None, :]
                B[:, j] = 2 - A[keep][:, j]
                LB, UB = minmax(B); ninst += 1
                if LB != UB:
                    bad += 1
                tab[(k, UB, len(ctype) > 1)] += 1
                if UB > Fr(4, 3):
                    viol.append(('rho*>4/3', gi, M, M[j], str(UB)))
                if k is not None and UB != 1 + Fr(1, k):
                    viol.append(('law 1+1/k', gi, M, M[j], str(UB), k))
            # (c) compactified R at core-vertex roots
            if doR:
                for u in range(N):
                    f0 = [i for i in range(nM) if u in M[i]][0]
                    others = [i for i in range(nM) if i != f0]
                    idx = [i for i, e in enumerate(edges) if u in e]
                    keep = (Mcols[:, others] >= 1).all(axis=1) & (A[:, idx].sum(axis=1) == 2)
                    Au = A[keep]; inner = np.where(Au[:, f0] == 1, 1, 2)[:, None]
                    Aext = np.hstack([Au, inner]).astype(np.int8)
                    for mu in (Fr(1, 2), Fr(2, 3)):
                        rho0 = Fr(2) / (2 - mu)
                        for d in extreme_d([x[i] for i in idx], mu):
                            z = list(x) + [Fr(1)]
                            for i, di in zip(idx, d):
                                z[i] = x[i] - di
                            r = tstar_enum(Aext, z, rho0)
                            Rcnt[(str(mu), r['status'])] += 1
                            if r['status'] != 'UPPER-CERT':
                                viol.append(('compact R', gi, M, u, str(mu), [str(t) for t in d], r['status'], str(r.get('lb'))))
        if stopped:
            break
    print(f"N={N}: {ncores} cores (graph, matching) up to isomorphism, {ninst} chain instances; uncertified LPs: {bad}; "
          f"{'STOPPED at time limit, graph %d of %d' % (gi, len(graphs)) if stopped else 'complete'} [{time.time()-t0:.0f}s]")
    print("  rho_inf: (k_odd, rho_inf, non-Hamiltonian 2-factor): count")
    for key, v in sorted(tabinf.items(), key=lambda t: (t[0][0] or 99, t[0][1], t[0][2])):
        print(f"     k={key[0]}  rho_inf={key[1]}  several half-cycles={key[2]}: {v}")
    print("  rho*(core,e): (k_odd, rho*, non-Hamiltonian 2-factor): count")
    for key, v in sorted(tab.items(), key=lambda t: (t[0][0] or 99, t[0][1], t[0][2])):
        print(f"     k={key[0]}  rho*={key[1]}  several half-cycles={key[2]}: {v}" + (f"   [1+1/k = {1 + Fr(1, key[0])}]" if key[0] else ""))
    if doR:
        print("  compactified R at core-vertex roots, (mu, status): count:", dict(Rcnt))
    print(f"  violations ({len(viol)}):", viol[:20], flush=True)
