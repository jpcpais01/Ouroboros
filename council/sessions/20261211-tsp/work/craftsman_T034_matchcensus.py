"""CRAFTSMAN T034: exact census of ARCHITECT's Theorem M (T027) / SCHOLAR's CNP (T028) on cubic cores H = F + M.

Core: H simple cubic, M perfect matching (x = 1), F = H - M (x = 1/2), G = F + 2M 4-edge-connected (x a subtour point).
A perfect matching N of H is GOOD iff H - (N cap F) is connected.
    t(core) = min over laws on GOOD perfect matchings of max_e Pr[e in N]          (>= 1/3 always; CNP <=> t = 1/3)
Exact: float LP (HiGHS), rational law -> exact UB, rational edge weights -> exact LB = min over ALL good matchings.
rho_inf(core) exact from craftsman_T020_rhoinf.rho_core.

Certificates (one JSON line per core) go to the file given by --cert (gzip):
   {"n":..,"half":[..],"one":[..],"rho_inf":"p/q","t":"p/q","law":[[[edge indices of N], "w"],..],
    "dual":["y_e",..] (only when t > 1/3), "ngood":..,"npm":..}
Independent verifier: craftsman_T034_matchcensus_verify.py.

Usage: python3 craftsman_T034_matchcensus.py twofactor N samples seed --cert file
       python3 craftsman_T034_matchcensus.py cv N --cert file
       python3 craftsman_T034_matchcensus.py cubic N tries --cert file     (all sampled connected cubic graphs, every M)
"""
import sys, json, gzip, time, random
from fractions import Fraction as Fr
from math import gcd
from collections import Counter
import numpy as np
from scipy.optimize import linprog
import networkx as nx
from craftsman_T011_core import tight_cuts
from craftsman_T020_rhoinf import rho_core, cv_classes, support


def perfect_matchings(n, E):
    adj = {v: [] for v in range(n)}
    for k, (a, b) in enumerate(E):
        adj[a].append((b, k)); adj[b].append((a, k))
    res = []

    def rec(free, cur):
        if not free:
            res.append(tuple(sorted(cur))); return
        v = min(free)
        for (w, k) in adj[v]:
            if w in free:
                rec(free - {v, w}, cur + [k])
    rec(frozenset(range(n)), [])
    return res


def connected(n, E, removed):
    par = list(range(n))

    def find(v):
        while par[v] != v:
            par[v] = par[par[v]]; v = par[v]
        return v
    c = n
    for k, (a, b) in enumerate(E):
        if k in removed:
            continue
        ra, rb = find(a), find(b)
        if ra != rb:
            par[ra] = rb; c -= 1
    return c == 1


def cert_minmax(A):
    """min over laws on columns of max_i (A mu)_i ; returns LB, UB (Fractions), law {col: Fr}, dual [Fr] (sum 1)"""
    A = np.asarray(A, dtype=np.int64); r, k = A.shape
    Aub = np.hstack([A.astype(float), -np.ones((r, 1))]); Aeq = np.hstack([np.ones((1, k)), np.zeros((1, 1))])
    c = np.zeros(k + 1); c[-1] = 1
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(r), A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * k + [(None, None)], method='highs-ds')
    assert res.status == 0, res.message
    mu = np.clip(res.x[:k], 0, None); w = np.clip(-res.ineqlin.marginals, 0, None)
    best = None
    for d in (12, 60, 1000, 10**5, 10**7):
        muF = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in mu]; s = sum(muF)
        muF = [f / s for f in muF]
        UB = max(sum(int(A[i, j]) * muF[j] for j in range(k) if muF[j]) for i in range(r))
        wF = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in w]; sw = sum(wF)
        wF = [f / sw for f in wF]
        LB = min(sum(int(A[i, j]) * wF[i] for i in range(r) if wF[i]) for j in range(k))
        if best is None or UB - LB < best[1] - best[0]:
            best = (LB, UB, {j: muF[j] for j in range(k) if muF[j]}, wF)
        if LB == UB:
            break
    return best


def census_core(n, half, one):
    E = list(half) + list(one); nh = len(half)
    P = perfect_matchings(n, E)
    good = [N for N in P if connected(n, E, set(k for k in N if k < nh))]
    LBr, UBr, _ = rho_core(n, half, one, 'inf')
    assert LBr == UBr
    rec = dict(n=n, half=[list(e) for e in half], one=[list(e) for e in one], rho_inf=str(LBr), npm=len(P), ngood=len(good))
    if not good:
        rec.update(t=None, law=[]); return LBr, None, rec
    A = np.zeros((len(E), len(good)), dtype=np.int64)
    for j, N in enumerate(good):
        A[list(N), j] = 1
    LB, UB, law, dual = cert_minmax(A)
    assert LB == UB, (LB, UB)
    rec.update(t=str(UB), law=[[list(good[j]), str(w)] for j, w in law.items()])
    if UB > Fr(1, 3):
        rec['dual'] = [str(y) for y in dual]
    return LBr, UB, rec


def cores_twofactor(N, samples, seed):
    """identical random stream to craftsman_T020_rhoinf_2factor.py"""
    from craftsman_T020_rhoinf_2factor_gen import partitions
    rng = random.Random(seed); seen = set()
    for part in partitions(N):
        if len(part) < 2:
            continue
        half = []; s = 0
        for L in part:
            half += [(s + i, s + (i + 1) % L) for i in range(L)]; s += L
        hs = set((min(a, b), max(a, b)) for a, b in half)
        done = 0; tries = 0
        while done < samples and tries < 60 * samples:
            tries += 1
            perm = list(range(N)); rng.shuffle(perm)
            one = [(min(perm[2 * i], perm[2 * i + 1]), max(perm[2 * i], perm[2 * i + 1])) for i in range(N // 2)]
            if any(e in hs for e in one) or (part, tuple(sorted(one))) in seen:
                continue
            E = [(min(a, b), max(a, b)) for a, b in half] + [e for e in one for _ in range(2)]
            if tight_cuts(N, E) is None:
                continue
            seen.add((part, tuple(sorted(one)))); done += 1
            yield N, [(min(a, b), max(a, b)) for a, b in half], one


def cores_cv(N):
    for p in cv_classes(N):
        Cy, Ch = support(N, p)
        yield N, [(min(a, b), max(a, b)) for a, b in Cy], [(min(a, b), max(a, b)) for a, b in Ch]


def cores_cubic(n, tries):
    out = []
    for k in range(tries):
        G = nx.random_regular_graph(3, n, seed=5000 + k)
        if not nx.is_connected(G) or any(nx.is_isomorphic(G, H) for H in out):
            continue
        out.append(G)
    print(f"   n={n}: {len(out)} connected cubic graphs (up to isomorphism)", flush=True)
    for G in out:
        E = sorted((min(a, b), max(a, b)) for a, b in G.edges())
        for M in perfect_matchings(n, E):
            one = [E[k] for k in M]; half = [e for k, e in enumerate(E) if k not in M]
            if tight_cuts(n, half + [e for e in one for _ in range(2)]) is None:
                continue
            yield n, half, one


if __name__ == '__main__':
    mode = sys.argv[1]; ci = sys.argv.index('--cert'); certfile = sys.argv[ci + 1]; args = sys.argv[2:ci]; t0 = time.time()
    if mode == 'twofactor':
        gen = cores_twofactor(int(args[0]), int(args[1]), int(args[2]))
    elif mode == 'cv':
        gen = cores_cv(int(args[0]))
    else:
        gen = cores_cubic(int(args[0]), int(args[1]))
    tab = Counter(); ncore = 0; kill = 0; fails = []
    with gzip.open(certfile, 'wt') as f:
        for (n, half, one) in gen:
            r, t, rec = census_core(n, half, one)
            f.write(json.dumps(rec) + "\n"); ncore += 1
            tab[(str(r), str(t))] += 1
            if t is None or t > Fr(1, 3):
                fails.append((r, t, one if mode != 'cubic' else (half, one)))
                if r == Fr(4, 3):
                    kill += 1; print("   !!! core at rho_inf = 4/3 WITHOUT a good 1/3 matching law:", n, half, one, t, flush=True)
    print(f"{mode} {' '.join(args)}: {ncore} cores; matching law fails (t > 1/3) on {len(fails)}; failures at rho_inf = 4/3: {kill}"
          f"  [{time.time()-t0:.0f}s]")
    print("   (rho_inf, t): count  ", ", ".join(f"({a}, {b}): {c}" for (a, b), c in sorted(tab.items(), key=lambda z: (Fr(z[0][0]), z[0][1]))))
    if fails:
        print("   max rho_inf among failures:", max(r for r, _, _ in fails), "; values:", dict(Counter(str(r) for r, _, _ in fails)))
        for r, t, c in fails[:3]:
            print("   example failure: rho_inf", r, "t", t, c)
    sys.stdout.flush()
