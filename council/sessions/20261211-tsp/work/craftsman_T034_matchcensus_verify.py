"""CRAFTSMAN T034: independent verifier for the certificates of craftsman_T034_matchcensus.py  (no code shared with it).

For every line (core H = F + M):  re-enumerates all perfect matchings of H, recomputes which are GOOD (H - (N cap F) connected,
BFS), and checks with Fractions
   * the law is a probability law on GOOD perfect matchings and max_e Pr[e in N] == t;
   * if t > 1/3: the dual y >= 0, sum y = 1, and min over ALL good N of y(N) == t      (so t is exact, CNP fails);
   * if t == 1/3: CNP holds (t >= 1/3 always: every N has n/2 of the 3n/2 edges).
For the cores with t > 1/3 it also computes, with its own LP + exact rounding,
   rho_PM = min rho : law on GOOD N with  1 + Pr[m in N] <= rho (m in M),  2 (1 - Pr[f in N]) <= rho (f in F)
(the limit LP restricted to the matching tours F_N of Theorem M, ANY marginals).  rho_inf is copied from the certificate.
Usage: python3 craftsman_T034_matchcensus_verify.py cert1.jsonl.gz cert2.jsonl.gz ...
"""
import sys, json, gzip
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
from scipy.optimize import linprog


def all_pms(n, E):
    out = []

    def go(used, k, cur):
        if len(cur) * 2 == n:
            out.append(frozenset(cur)); return
        v = next(u for u in range(n) if not (used >> u) & 1)
        for j, (a, b) in enumerate(E):
            if (a == v or b == v) and not (used >> a) & 1 and not (used >> b) & 1:
                go(used | (1 << a) | (1 << b), j, cur + [j])
    go(0, 0, [])
    return out


def is_conn(n, E, drop):
    adj = [[] for _ in range(n)]
    for j, (a, b) in enumerate(E):
        if j not in drop:
            adj[a].append(b); adj[b].append(a)
    seen = {0}; st = [0]
    while st:
        v = st.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w); st.append(w)
    return len(seen) == n


def exact_minmax(rows):
    """rows: list of integer lists (rows x cols).  min over laws of max row.  Returns (LB, UB)."""
    A = np.array(rows, dtype=float); r, k = A.shape
    res = linprog(np.r_[np.zeros(k), 1.0], A_ub=np.hstack([A, -np.ones((r, 1))]), b_ub=np.zeros(r),
                  A_eq=np.r_[np.ones(k), 0.0][None, :], b_eq=[1.0], bounds=[(0, None)] * k + [(None, None)], method='highs-ds')
    mu = np.clip(res.x[:k], 0, None); w = np.clip(-res.ineqlin.marginals, 0, None); best = None
    for d in (12, 60, 1000, 10**5, 10**7):
        m = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in mu]; s = sum(m); m = [x / s for x in m]
        UB = max(sum(rows[i][j] * m[j] for j in range(k) if m[j]) for i in range(r))
        y = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in w]; s = sum(y); y = [x / s for x in y]
        LB = min(sum(rows[i][j] * y[i] for i in range(r) if y[i]) for j in range(k))
        if best is None or UB - LB < best[1] - best[0]:
            best = (LB, UB)
        if LB == UB:
            break
    return best


tot = Counter(); bad = 0; table = Counter(); rigid_fail = []
for fn in sys.argv[1:]:
    with gzip.open(fn, 'rt') as f:
        for line in f:
            c = json.loads(line); n = c['n']; half = [tuple(e) for e in c['half']]; one = [tuple(e) for e in c['one']]
            E = half + one; nh = len(half); ok = True
            deg = Counter(v for e in E for v in e)
            ok &= len(set(E)) == len(E) and all(deg[v] == 3 for v in range(n)) and len(one) * 2 == n and len(set(v for e in one for v in e)) == n
            P = all_pms(n, E)
            good = set(N for N in P if is_conn(n, E, set(j for j in N if j < nh)))
            ok &= len(P) == c['npm'] and len(good) == c['ngood']
            tot['cores'] += 1
            if c['t'] is None:
                tot['no good matching'] += 1; bad += not ok; continue
            t = Fr(c['t']); law = [(frozenset(N), Fr(w)) for N, w in c['law']]
            ok &= all(N in good and w > 0 for N, w in law) and sum(w for _, w in law) == 1
            ok &= max(sum(w for N, w in law if j in N) for j in range(len(E))) == t and t >= Fr(1, 3)
            if t > Fr(1, 3):
                y = [Fr(v) for v in c['dual']]
                ok &= all(v >= 0 for v in y) and sum(y) == 1 and min(sum(y[j] for j in N) for N in good) == t
                G = sorted(good, key=sorted)
                rows = [[1 + (j in N) for N in G] for j in range(nh, len(E))] + [[2 - 2 * (j in N) for N in G] for j in range(nh)]
                LB, UB = exact_minmax(rows)
                ok &= LB == UB
                table[(c['rho_inf'], str(t), str(UB))] += 1; tot['CNP fails (t > 1/3)'] += 1
                if Fr(c['rho_inf']) == Fr(4, 3):
                    rigid_fail.append((n, one, str(t), str(UB)))
            else:
                tot['CNP holds (t = 1/3)'] += 1
                if Fr(c['rho_inf']) == Fr(4, 3):
                    tot['rho_inf = 4/3 with CNP'] += 1
            if Fr(c['rho_inf']) == Fr(4, 3):
                tot['rho_inf = 4/3'] += 1
            bad += not ok
    print(f"{fn}: running totals {dict(tot)}; certificate lines that FAIL verification: {bad}", flush=True)
print("failures of CNP, (rho_inf, t, rho_PM): count  ", ", ".join(f"({a}, {b}, {c}): {k}" for (a, b, c), k in sorted(table.items(), key=lambda z: (Fr(z[0][0]), z[0][1]))))
print(f"cores at rho_inf = 4/3 without a good 1/3-law: {len(rigid_fail)}")
for r in rigid_fail:
    print("   n =", r[0], " M =", r[1], " t =", r[2], " rho_PM =", r[3])
