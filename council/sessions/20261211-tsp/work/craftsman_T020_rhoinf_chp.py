"""CRAFTSMAN T020: rho_infinity on the Cook-Hougardy-Petrich vertex lists (ALL vertices of the subtour polytope, n <= 12).

For a vertex x (any denominators) and D = the set of ALL its 1-edges, the Subdivision Lemma LP (ARCHITECT T017) at
theta = 1 (every 1-edge replaced by an infinitely long 1-path):
   rho_inf(x) = min rho : law on tours of supp(x), mult in {0,1,2},
                E mult_f <= rho x_f (x_f < 1),   E mult_e + 2 Pr[mult_e = 0] <= rho (x_e = 1).
and at theta = 0 the plain rho_CV(x) (tours inside supp x).  rho_inf(x) > 4/3 would refute the four-thirds conjecture
(the subdivided points x^(l) are subtour points and rho_CV <= integrality gap).
Columns: O = odd edges (an even subgraph of supp x); theta = 1: non-O 1-edges doubled, components joined by a spanning
tree of doubled fractional edges of the quotient; theta = 0: components of O joined by a spanning tree of doubled edges.
Exact certificates as in craftsman_T020_rhoinf.py (rational primal law, rational dual row weights, LB == UB).
Usage: python3 craftsman_T020_rhoinf_chp.py FILE n [half|all] [maxcount] [seed]
"""
import sys, re, time, itertools, random
from fractions import Fraction as Fr
from math import gcd
from collections import Counter
import numpy as np
from craftsman_T020_rhoinf import even_subgraphs, quotient_trees, certify_minmax


def read_chp(path, n):
    tok = re.compile(r'^\d{1,3}/\d{1,3}$')
    E = list(itertools.combinations(range(n), 2)); out = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith('c'):
                continue
            parts = line.split()
            if len(parts) != len(E) or not all(tok.match(p) for p in parts):
                raise ValueError("unexpected line")
            vals = [Fr(int(p.split('/')[0]), int(p.split('/')[1])) for p in parts]
            out.append(([e for e, v in zip(E, vals) if v > 0], [v for v in vals if v > 0]))
    return out


def columns_x(n, edges, x, theta_one=True):
    """integer cost columns, common scale L = lcm of numerators of x:  row f: mult_f * L / x_f  (x_f < 1);
    row e (x_e = 1): L * (mult_e + 2*theta*[mult_e = 0])."""
    m = len(edges); L = 1
    for v in x:
        L = L * v.numerator // gcd(L, v.numerator)
    unit = [int(L / v) for v in x]; isD = [v == 1 for v in x]
    blocks = []
    for O in even_subgraphs(n, edges):
        par = list(range(n))

        def find(v):
            while par[v] != v:
                par[v] = par[par[v]]; v = par[v]
            return v
        base = np.zeros(m, dtype=np.int64)
        for k, (u, v) in enumerate(edges):
            if (O >> k) & 1:
                par[find(u)] = find(v); base[k] = unit[k]
            elif isD[k] and theta_one:
                par[find(u)] = find(v); base[k] = 2 * unit[k]
        roots = sorted(set(find(v) for v in range(n))); lab = {r: i for i, r in enumerate(roots)}
        cand = []; ea = []; eb = []
        for k, (u, v) in enumerate(edges):
            if (O >> k) & 1 or (isD[k] and theta_one):
                continue
            a, b = lab[find(u)], lab[find(v)]
            if a != b:
                cand.append(k); ea.append(a); eb.append(b)
        tr = quotient_trees(len(roots), np.array(ea, dtype=np.int64), np.array(eb, dtype=np.int64))
        if len(tr) == 0:
            continue
        A = np.repeat(base[None, :], len(tr), axis=0)
        if tr.shape[1]:
            cand = np.array(cand, dtype=np.int64); sel = cand[tr]
            add = 2 * np.array(unit, dtype=np.int64)[sel]
            np.add.at(A, (np.repeat(np.arange(len(tr)), tr.shape[1]), sel.ravel()), add.ravel())
        blocks.append(A)
    return np.unique(np.vstack(blocks), axis=0).T, L


def rho_x(n, edges, x, theta_one=True):
    A, L = columns_x(n, edges, x, theta_one)
    LB, UB = certify_minmax(A)[:2]
    return LB / L, UB / L, A.shape[1]


if __name__ == '__main__':
    path, n = sys.argv[1], int(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'all'
    maxc = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9; rng = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 20)
    V = read_chp(path, n)
    sel = [(e, x) for (e, x) in V if mode == 'all' or all(v.denominator <= 2 for v in x)]
    tot = len(sel)
    if len(sel) > maxc:
        sel = rng.sample(sel, maxc)
    print(f"# {path}: {len(V)} vertices, {tot} in mode {mode}, {len(sel)} tested", flush=True)
    t0 = time.time(); hist = Counter(); joint = Counter(); nb = 0; worst = None; bycount = Counter()
    for i, (edges, x) in enumerate(sel):
        if not any(v == 1 for v in x):
            L0, U0, _ = rho_x(n, edges, x, False); LI, UI = L0, U0
        else:
            L0, U0, _ = rho_x(n, edges, x, False); LI, UI, _ = rho_x(n, edges, x, True)
        if L0 != U0 or LI != UI:
            nb += 1; print("   BRACKET", edges, x, L0, U0, LI, UI, flush=True)
        hist[UI] += 1; joint[(U0, UI)] += 1
        den = max(v.denominator for v in x); bycount[(den, UI)] += 1
        if worst is None or UI > worst[0]:
            worst = (UI, U0, edges, x)
        if UI > Fr(4, 3):
            print("   !!! rho_inf > 4/3 :", edges, x, LI, UI, flush=True)
        if i % 500 == 0:
            print(f"   .. {i}/{len(sel)} [{time.time()-t0:.0f}s] max so far {worst[0]}", flush=True)
    print(f"n={n}: all certified exactly: {nb == 0};  max rho_inf = {worst[0]} (rho_CV of that vertex {worst[1]})")
    print(f"   worst vertex: edges {worst[2]}  x {[str(v) for v in worst[3]]}")
    print("   histogram of rho_inf:", ", ".join(f"{k}: {v}" for k, v in sorted(hist.items())))
    print("   max rho_inf by max denominator:", ", ".join(f"den {d}: {max(k for (dd, k) in bycount if dd == d)}" for d in sorted(set(dd for dd, _ in bycount))))
    print("   pairs (rho_CV, rho_inf) with rho_inf >= 5/4:", ", ".join(f"({a}, {b}): {v}" for (a, b), v in sorted(joint.items()) if b >= Fr(5, 4)))
    print(f"   total time {time.time()-t0:.0f}s", flush=True)
