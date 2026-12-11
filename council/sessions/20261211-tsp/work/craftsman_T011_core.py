"""CRAFTSMAN T011 core: exact 'tours inside 2x' computations for 4-regular 4-edge-connected multigraphs G = 2x.

Objects
  valid R      : even subgraph of G (element of the cycle space) with G-R connected.  F = G-R is a tour inside 2x.
  p*(G)        : max over laws on valid R of  min over 4-cuts S (singletons included) of Pr[R meets delta(S)]     (H(p), cut form)
  pE*(G,e)     : max over laws on valid R containing e of  min over f != e of Pr[f in R]                          (ECR(p), edge form)
  rho_T(x)     : min over laws on ALL tours in supp(x) (doubling allowed) of max over tight S of E|F cap delta(S)|/2.
                 Always rho_T(x) <= 2 - p*(2x).

Exactness.  Every LP is solved in floating point (HiGHS dual simplex) and then CERTIFIED in exact integer arithmetic:
  primal certificate: a rational law mu  (rounded vertex solution)  -> exact lower bound  LB = min_row (A mu)
  dual   certificate: rational weights w (rounded dual solution)    -> exact upper bound  UB = max_col (w^T A)
  LB == UB (as Fractions) is a proof of the value.  If the rounding fails we report the bracket [LB, UB].
For rho_T the lower bound is an explicit integer cut metric c_w = sum_S w_S delta(S) and an exact Held-Karp optimum:
  rho_T(x) >= OPT(c_w) / (2 sum w).   If OPT(c_w) = (2 - p*) * 2 sum w then rho_T(x) = 2 - p* exactly.
"""
import numpy as np
from fractions import Fraction
from math import gcd
from scipy.optimize import linprog

U = np.uint64


def cycle_space(n, E):
    m = len(E)
    parent = {0: (None, None)}; order = [0]; intree = set()
    adj = {v: [] for v in range(n)}
    for k, (i, j) in enumerate(E):
        adj[i].append((j, k)); adj[j].append((i, k))
    for v in order:
        for (w, k) in adj[v]:
            if w not in parent:
                parent[w] = (v, k); order.append(w); intree.add(k)
    assert len(order) == n, "graph not connected"

    def ptr(v):
        mk = 0
        while parent[v][0] is not None:
            mk ^= 1 << parent[v][1]; v = parent[v][0]
        return mk
    basis = [(1 << k) ^ ptr(i) ^ ptr(j) for k, (i, j) in enumerate(E) if k not in intree]
    assert len(basis) == m - n + 1
    el = np.array([0], dtype=U)
    for b in basis:
        el = np.concatenate([el, el ^ U(b)])
    return el


def valid_R(n, E):
    """all even subgraphs R (edge bitmasks, uint64) such that G - R is connected and spanning"""
    el = cycle_space(n, E)
    has = [((el >> U(k)) & U(1)) == 0 for k in range(len(E))]      # edge k present in G-R
    reach = np.ones(len(el), dtype=np.int64)                        # vertex bitmask, start at vertex 0
    while True:
        old = reach.copy()
        for k, (u, v) in enumerate(E):
            touch = has[k] & ((((reach >> u) | (reach >> v)) & 1) == 1)
            reach[touch] |= (1 << u) | (1 << v)
        if np.array_equal(old, reach):
            break
    return el[reach == (1 << n) - 1]


def cut_table(n, E):
    """returns (S array, edge-mask array, size array) for all nonempty S not containing vertex n-1"""
    S = np.arange(1, 1 << (n - 1), dtype=np.int64)
    em = np.zeros(len(S), dtype=U); sz = np.zeros(len(S), dtype=np.int64)
    for k, (u, v) in enumerate(E):
        b = ((S >> u) ^ (S >> v)) & 1
        em |= (b.astype(U) << U(k)); sz += b
    return S, em, sz


def tight_cuts(n, E):
    S, em, sz = cut_table(n, E)
    if sz.min() < 4:
        return None
    t = sz == 4
    return S[t], em[t]


def certify_maxmin(A, D=(60, 1000, 10**5, 10**7)):
    """max_mu min_i (A mu)_i over probability vectors mu, A a 0/1 (or small integer) matrix rows x cols.
    Returns (LB, UB, mu_cert, w_cert) with LB, UB Fractions; LB == UB means exactly certified."""
    A = np.asarray(A, dtype=np.int64)
    r, k = A.shape
    Aub = np.hstack([-A.astype(float), np.ones((r, 1))])
    Aeq = np.hstack([np.ones((1, k)), np.zeros((1, 1))])
    c = np.zeros(k + 1); c[-1] = -1
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(r), A_eq=Aeq, b_eq=[1.0],
                  bounds=[(0, None)] * k + [(None, None)], method='highs-ds')
    assert res.status == 0, res.message
    mu = np.clip(res.x[:k], 0, None); w = np.clip(-res.ineqlin.marginals, 0, None)
    best = None
    for d in D:
        # primal
        muF = [Fraction(float(v)).limit_denominator(d) if v > 1e-9 else Fraction(0) for v in mu]
        s = sum(muF)
        L = 1
        for f in muF:
            L = L * f.denominator // gcd(L, f.denominator)
        mi = np.array([int(f * L) for f in muF], dtype=object)
        LB = Fraction(int(min(A.astype(object) @ mi)), int(s * L))
        # dual
        wF = [Fraction(float(v)).limit_denominator(d) if v > 1e-9 else Fraction(0) for v in w]
        sw = sum(wF)
        Lw = 1
        for f in wF:
            Lw = Lw * f.denominator // gcd(Lw, f.denominator)
        wi = np.array([int(f * Lw) for f in wF], dtype=object)
        UB = Fraction(int(max(wi @ A.astype(object))), int(sw * Lw))
        cand = (LB, UB, (mi, int(s * L)), (wi, int(sw * Lw)))
        if best is None or (UB - LB) < (best[1] - best[0]):
            best = cand
        if LB == UB:
            break
    return best


def pstar(n, E, want=False):
    """exact p*(G) (cut form).  Returns None if G is not 4-edge-connected."""
    tc = tight_cuts(n, E)
    if tc is None:
        return None
    S, em = tc
    R = valid_R(n, E)
    H = (R[None, :] & em[:, None]) != 0                 # tight x valid
    Hu = np.unique(H, axis=1)
    LB, UB, muc, wc = certify_maxmin(Hu)
    if want:
        return LB, UB, S, em, R, wc
    return LB, UB, len(S), len(R)


def pedge(n, E, e, R=None):
    """exact ECR value: max law on valid R containing edge index e of min_{f != e} Pr[f in R]"""
    if R is None:
        R = valid_R(n, E)
    Re = R[((R >> U(e)) & U(1)) == 1]
    rows = [k for k in range(len(E)) if k != e]
    A = np.array([((Re >> U(k)) & U(1)) for k in rows], dtype=np.int64)
    LB, UB, _, _ = certify_maxmin(A)
    return LB, UB


def held_karp(n, c):
    """exact optimal Hamiltonian cycle value for a symmetric integer cost matrix c (list of lists), n <= 16"""
    N = n - 1                                             # vertices 0..n-2 visited, n-1 is the depot
    INF = 1 << 60
    c = np.array(c, dtype=np.int64)
    dp = np.full((1 << N, N), INF, dtype=np.int64)
    for j in range(N):
        dp[1 << j, j] = c[n - 1, j]
    cc = c[:N, :N]
    for mask in range(1, 1 << N):
        row = dp[mask]
        if row.min() >= INF:
            continue
        # extend from every j in mask to every k not in mask
        best = (row[:, None] + cc).min(axis=0)             # best[k] = min_j row[j] + c[j,k]
        for k in range(N):
            if not (mask >> k) & 1:
                nm = mask | (1 << k)
                if best[k] < dp[nm, k]:
                    dp[nm, k] = best[k]
    return int((dp[(1 << N) - 1] + c[:N, n - 1]).min())


def rhoT_lower(n, E, S, em, wc):
    """exact lower bound on rho_T(x), x = G/2, from the integer cut weights wc = (w_int, sum):
    cost c_e = sum_{S tight, e in delta(S)} w_S on support edges, shortest-path closure, exact Held-Karp."""
    wi, sw = wc
    INF = 1 << 50
    c = [[INF] * n for _ in range(n)]
    for i in range(n):
        c[i][i] = 0
    for k, (u, v) in enumerate(E):
        ce = sum(int(wi[t]) for t in range(len(S)) if (int(em[t]) >> k) & 1)
        c[u][v] = c[v][u] = min(c[u][v], ce)
    for a in range(n):
        for i in range(n):
            for j in range(n):
                if c[i][a] + c[a][j] < c[i][j]:
                    c[i][j] = c[i][a] + c[a][j]
    opt = held_karp(n, c)
    return Fraction(opt, 2 * sw)


def envelope(a, b, c):
    """E(a,b,c): two triangles (x=1/2) joined by three paths of x=1 edges with a,b,c inner vertices"""
    E = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]; nxt = 6
    for i, k in enumerate((a, b, c)):
        chain = [i] + list(range(nxt, nxt + k)) + [3 + i]; nxt += k
        for u, v in zip(chain, chain[1:]):
            E += [(min(u, v), max(u, v))] * 2
    return nxt, E
