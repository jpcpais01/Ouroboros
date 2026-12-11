"""CRAFTSMAN T020: rho_infinity(core) of the ARCHITECT's Subdivision Lemma (T017) on the Carr-Vempala cores C + 2M.

Core x: Hamiltonian cycle C on N vertices with x = 1/2, perfect matching M of chords with x = 1, G = 2x 4-edge-connected.
D = M (all 1-edges), every chord replaced by a 1-path of l edges, theta = 1 - 1/l in [0,1].
Subdivision Lemma LP on the core:
    rho_theta(x) = min rho :  law on core tours F (connected Eulerian spanning, multiplicities in {0,1,2} on supp x)
                   2 E mult_f                         <= rho        (f in C,  x_f = 1/2)
                   E mult_e + 2 theta Pr[mult_e = 0]  <= rho        (e in M,  x_e = 1)
theta = 0 is the core itself (rho_CV with tours inside supp), theta = 1 is rho_infinity.

Enumeration of the Pareto-relevant tours.  O = set of odd (single) edges = an even subgraph of the cubic support graph
(2^(N/2+1) of them).  The other edges have multiplicity 0 or 2.
  mode 'inf'  (theta = 1): an even chord costs 2 whether omitted or doubled, so it is doubled (dominant); the components
      of O + 2(M - O) are then joined by a spanning tree of doubled C-edges of the quotient (minimal doubling).
  mode 'gen'  (any theta): the components of O (isolated vertices included) are joined by a spanning tree of doubled
      edges of the quotient, C-edges or chords; all other even edges omitted.  (Any tour dominates one of these.)
Exactness: float LP (HiGHS), then rational primal law -> exact upper bound, rational dual row weights -> exact lower
bound = min over ALL enumerated columns.  LB == UB is a proof of the value given the enumeration.

Usage: python3 craftsman_T020_rhoinf.py N [mode] [theta as fraction p/q]     (default mode inf, theta 1)
       python3 craftsman_T020_rhoinf.py check                                 (sanity: Theorem E on the prism core, gen vs inf)
"""
import sys, time, itertools
from fractions import Fraction as Fr
from math import gcd
from functools import lru_cache
from collections import Counter
import numpy as np
from scipy.optimize import linprog
from craftsman_T011_core import tight_cuts, pstar
from craftsman_T011_cv_hunt import matchings, canon, graph


@lru_cache(maxsize=None)
def combos(m, r):
    return np.array(list(itertools.combinations(range(m), r)), dtype=np.int64).reshape(-1, r)


def quotient_trees(k, ea, eb):
    """all spanning trees of the multigraph on k nodes with edges (ea[i], eb[i]); returns index array (ntrees, k-1)"""
    m = len(ea)
    if k == 1:
        return np.zeros((1, 0), dtype=np.int64)
    if m < k - 1:
        return np.zeros((0, k - 1), dtype=np.int64)
    idx = combos(m, k - 1)
    A = ea[idx]; B = eb[idx]
    reach = np.ones(len(idx), dtype=np.int64)
    while True:
        old = reach.copy()
        for j in range(k - 1):
            a = A[:, j]; b = B[:, j]
            touch = (((reach >> a) | (reach >> b)) & 1) == 1
            reach[touch] |= (1 << a[touch]) | (1 << b[touch])
        if np.array_equal(old, reach):
            break
    return idx[reach == (1 << k) - 1]


def support(N, p):
    """support edges: N cycle edges (i,i+1), then N/2 chords"""
    Cy = [(i, (i + 1) % N) for i in range(N)]
    Ch = [(i, p[i]) for i in range(N) if p[i] > i]
    return Cy, Ch


def even_subgraphs(N, edges):
    """all elements of the cycle space of the (simple, connected) support graph, as python int bitmasks"""
    parent = {0: (None, None)}; order = [0]; intree = set()
    adj = {v: [] for v in range(N)}
    for k, (i, j) in enumerate(edges):
        adj[i].append((j, k)); adj[j].append((i, k))
    for v in order:
        for (w, k) in adj[v]:
            if w not in parent:
                parent[w] = (v, k); order.append(w); intree.add(k)

    def ptr(v):
        mk = 0
        while parent[v][0] is not None:
            mk ^= 1 << parent[v][1]; v = parent[v][0]
        return mk
    basis = [(1 << k) ^ ptr(i) ^ ptr(j) for k, (i, j) in enumerate(edges) if k not in intree]
    el = [0]
    for b in basis:
        el += [e ^ b for e in el]
    return el


def columns(N, p, mode, theta=Fr(1)):
    Cy, Ch = support(N, p)
    return columns_core(N, Cy, Ch, mode, theta)


def columns_core(n, half, one, mode, theta=Fr(1)):
    """general half-integral core: 'half' = list of 1/2-edges, 'one' = list of 1-edges (D = all of them), simple support.
    cost columns scaled by the denominator q of theta:  rows = half-edges then 1-edges;
    half row: 2*mult*q ; one row: q*mult + 2*theta*q*[mult = 0].   Returns unique integer columns (rows x cols), q."""
    N = len(half); nv = n; edges = list(half) + list(one); m = len(edges); q = theta.denominator; t2 = int(2 * theta * q)
    blocks = []
    for O in even_subgraphs(nv, edges):
        # union-find on the base graph
        par = list(range(nv))

        def find(v):
            while par[v] != v:
                par[v] = par[par[v]]; v = par[v]
            return v
        base = np.zeros(m, dtype=np.int64)
        for k, (u, v) in enumerate(edges):
            if (O >> k) & 1:
                par[find(u)] = find(v)
                base[k] = (2 * q) if k < N else q
            elif k >= N:
                if mode == 'inf':
                    par[find(u)] = find(v); base[k] = 2 * q          # doubled chord (dominant at theta = 1)
                else:
                    base[k] = t2                                     # omitted chord
        roots = sorted(set(find(v) for v in range(nv))); lab = {r: i for i, r in enumerate(roots)}; kc = len(roots)
        cand = []; ea = []; eb = []
        for k, (u, v) in enumerate(edges):
            if (O >> k) & 1 or (mode == 'inf' and k >= N):
                continue
            a, b = lab[find(u)], lab[find(v)]
            if a != b:
                cand.append(k); ea.append(a); eb.append(b)
        tr = quotient_trees(kc, np.array(ea, dtype=np.int64), np.array(eb, dtype=np.int64))
        if len(tr) == 0:
            continue
        cand = np.array(cand, dtype=np.int64)
        A = np.repeat(base[None, :], len(tr), axis=0)
        if tr.shape[1]:
            sel = cand[tr]                                           # doubled edges
            add = np.where(sel < N, 4 * q, 2 * q - t2)               # cycle edge doubled: 2*2*q ; chord doubled: 2q instead of t2
            np.add.at(A, (np.repeat(np.arange(len(tr)), tr.shape[1]), sel.ravel()), add.ravel())
        blocks.append(A)
    A = np.unique(np.vstack(blocks), axis=0)
    return A.T, q


def certify_minmax(A, D=(60, 1000, 10**5, 10**7, 10**9)):
    """min over laws mu on columns of max_i (A mu)_i.  Returns (LB, UB) exact Fractions."""
    A = np.asarray(A, dtype=np.int64); r, k = A.shape
    Aub = np.hstack([A.astype(float), -np.ones((r, 1))])
    Aeq = np.hstack([np.ones((1, k)), np.zeros((1, 1))])
    c = np.zeros(k + 1); c[-1] = 1
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(r), A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * k + [(None, None)], method='highs-ds')
    assert res.status == 0, res.message
    mu = np.clip(res.x[:k], 0, None); w = np.clip(-res.ineqlin.marginals, 0, None)
    best = None; Ao = A.astype(object)
    for d in D:
        muF = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in mu]; s = sum(muF)
        L = 1
        for f in muF:
            L = L * f.denominator // gcd(L, f.denominator)
        mi = np.array([int(f * L) for f in muF], dtype=object)
        UB = Fr(int(max(Ao @ mi)), int(s * L))
        wF = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in w]; sw = sum(wF)
        Lw = 1
        for f in wF:
            Lw = Lw * f.denominator // gcd(Lw, f.denominator)
        wi = np.array([int(f * Lw) for f in wF], dtype=object)
        LB = Fr(int(min(wi @ Ao)), int(sw * Lw))
        if best is None or UB - LB < best[1] - best[0]:
            best = (LB, UB, mu, wF, sw)
        if LB == UB:
            break
    return best


def rho_core(n, half, one, mode='inf', theta=Fr(1)):
    A, q = columns_core(n, half, one, mode, theta)
    LB, UB, mu, wF, sw = certify_minmax(A)
    return LB / q, UB / q, A.shape[1]


def envelope_core(a, b, c):
    half = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]; one = []; nxt = 6
    for i, k in enumerate((a, b, c)):
        chain = [i] + list(range(nxt, nxt + k)) + [3 + i]; nxt += k
        one += list(zip(chain, chain[1:]))
    return nxt, half, one


def rho(N, p, mode='inf', theta=Fr(1), want=False):
    A, q = columns(N, p, mode, theta)
    LB, UB, mu, wF, sw = certify_minmax(A)
    if want:
        return LB / q, UB / q, A, q, mu, wF, sw
    return LB / q, UB / q, A.shape[1]


def cv_classes(N):
    out = []
    for p in sorted(set(canon(p, N) for p in matchings(N))):
        if tight_cuts(N, graph(p, N)) is not None:
            out.append(p)
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        # Theorem E, prism core = C6 with chords (0,3)? no: the prism core is two triangles + 3 one-edges; as C + 2M it is
        # the N=6 class with partner tuple of the prism.  Check rho_theta = 1 + 1/(3 + 6/l) for l = 1,2,3,5 and infinity,
        # for every N=6 class print the values, and compare mode 'gen' with mode 'inf' at theta = 1 for N = 6, 8, 10.
        for N in (6, 8, 10):
            cl = cv_classes(N); bad = 0
            for p in cl:
                a = rho(N, p, 'inf'); b = rho(N, p, 'gen', Fr(1))
                bad += (a[0] != b[0] or a[0] != a[1] or b[0] != b[1])
            print(f"N={N}: {len(cl)} cores; mode gen == mode inf at theta=1 and both certified: {len(cl) - bad}/{len(cl)}")
        n, half, one = envelope_core(0, 0, 0)
        vals = []
        for l in (1, 2, 3, 5, 10):
            LB, UB, nc = rho_core(n, half, one, 'gen', Fr(l - 1, l)); vals.append((l, LB if LB == UB else (LB, UB)))
        LB, UB, nc = rho_core(n, half, one, 'inf'); LB2, UB2, _ = rho_core(n, half, one, 'gen', Fr(1))
        print(f"prism core, all three 1-edges subdivided l times: rho_l = " + ", ".join(f"l={l}: {v}" for l, v in vals)
              + f", l=inf: {LB if LB == UB else (LB, UB)} (gen: {LB2 if LB2 == UB2 else (LB2, UB2)})"
              f"   [Theorem E: " + ", ".join(str(1 + Fr(1, 3) / (1 + Fr(2, l))) for l in (1, 2, 3, 5, 10)) + ", 4/3]")
        for (a, b, c) in ((0, 0, 1), (0, 1, 1), (1, 1, 1), (0, 1, 2)):
            n, half, one = envelope_core(a, b, c)
            LB, UB, nc = rho_core(n, half, one, 'gen', Fr(0)); LI, UI, _ = rho_core(n, half, one, 'inf')
            H = sum(Fr(1, k + 1) for k in (a, b, c))
            print(f"E({a},{b},{c}) as its own core: rho_0 = {LB if LB == UB else (LB, UB)}  [Theorem E: {1 + 1 / (3 + 2 * H)}];  rho_inf(all 1-edges) = {LI if LI == UI else (LI, UI)}")
        sys.exit()
    N = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'inf'; theta = Fr(sys.argv[3]) if len(sys.argv) > 3 else Fr(1)
    t0 = time.time(); cl = cv_classes(N)
    print(f"N={N}: {len(cl)} four-edge-connected cores C+2M (dihedral classes); mode {mode}, theta = {theta}  [{time.time()-t0:.0f}s]", flush=True)
    hist = Counter(); joint = Counter(); nb = 0; worst = None; maxcols = 0
    for i, p in enumerate(cl):
        LB, UB, nc = rho(N, p, mode, theta); maxcols = max(maxcols, nc)
        if LB != UB:
            nb += 1; print("   BRACKET", p, LB, UB, float(LB), float(UB), flush=True)
        ps = pstar(N, graph(p, N))
        hist[UB] += 1; joint[(2 - ps[0], UB)] += 1
        if worst is None or UB > worst[0]:
            worst = (UB, p)
        if UB > Fr(4, 3):
            print("   !!! rho > 4/3 :", p, LB, UB, flush=True)
        if i % 100 == 0:
            print(f"   .. {i}/{len(cl)} [{time.time()-t0:.0f}s] max so far {worst[0]}", flush=True)
    print(f"N={N}: all certified exactly: {nb == 0};  max rho = {worst[0]} at {worst[1]};  max #columns {maxcols}")
    print("   histogram of rho:", ", ".join(f"{k}: {v}" for k, v in sorted(hist.items())))
    print("   joint (2 - p*, rho): ", ", ".join(f"({a}, {b}): {v}" for (a, b), v in sorted(joint.items())))
    print(f"   total time {time.time()-t0:.0f}s", flush=True)
