"""CRAFTSMAN T034: exact pi*(G) of the HERETIC's NB(pi) (T031).

G = 2x, x a half-integral subtour point (1/2-edges single, 1-edges doubled).  For a spanning tree T of G, K = G - T.
    pi*(G) = max over laws on spanning trees of  min over edge copies e of  Pr[ e in K and e is not a bridge of K ].
HERETIC's reduction: NB(pi) => tours inside G without doubling at ratio 2 - (4/3) pi   (pi = 1/2: 4/3 ; pi > 3/8: below 3/2).
Trivial ceiling: K has n+1 edges, so pi* <= (n+1)/(2n) = 1/2 + 1/(2n), with equality iff a bridgeless-cotree law is uniform.

Rows: the two copies of a doubled edge are exchanged by an automorphism, so one row per SIMPLE edge, value (x2):
   1/2-edge e : 2 [e not in tau, e not a bridge of H']          H' = support - (tau cap half-edges)
   1-edge m   : 2 if m not in tau ;  [m not a bridge of H'] if m in tau      (one copy in T, the other in K)
tau = the simple tree underlying T.  All simple spanning trees are enumerated (general mode); for G27/G18 the reduction of
craftsman_T016_qkill.py (trees tau of the truncated cubic graph H x choice of a half for each M-edge not in tau) with
column generation and exact pricing over ALL (tau, halves).
Exactness: rational law -> exact LB; rational row weights -> exact UB = max over ALL columns.  Certificates: --cert file.

Usage: python3 craftsman_T034_pistar.py named            (K5/2, K4-type cores, envelopes)
       python3 craftsman_T034_pistar.py cv N             (all C+2M cores)
       python3 craftsman_T034_pistar.py trunc            (G18 both ways, G27 prism, G27 K33)
"""
import sys, json, time, itertools
from fractions import Fraction as Fr
from math import gcd
from collections import Counter
import numpy as np
from scipy.optimize import linprog
from craftsman_T011_core import certify_maxmin
from craftsman_T016_q import spanning_trees, bridges
from craftsman_T020_rhoinf import cv_classes, support, envelope_core

U = np.uint64


def pistar_core(n, half, one, want=False):
    SE = [(min(a, b), max(a, b)) for a, b in list(half) + list(one)]; nh = len(half)
    assert len(set(SE)) == len(SE)
    mult = [1] * nh + [2] * len(one)
    T = spanning_trees(n, SE)
    B = bridges(n, SE, mult, T)                      # bridges of the cotree K, over simple edges
    rows = []
    for k in range(len(SE)):
        inT = ((T >> U(k)) & U(1)).astype(np.int64); br = ((B >> U(k)) & U(1)).astype(np.int64)
        if k < nh:
            rows.append(2 * (1 - inT) * (1 - br))
        else:
            rows.append(2 * (1 - inT) + inT * (1 - br))
    A, idx = np.unique(np.array(rows), axis=1, return_index=True)
    LB, UB, (mi, sL), (wi, sW) = certify_maxmin(A)
    out = dict(n=n, ntrees=len(T), ncols=A.shape[1], LB=LB / 2, UB=UB / 2, nbridgeless=int((B == 0).sum()))
    if want:
        law = [(int(T[idx[j]]), Fr(int(mi[j]), sL)) for j in range(A.shape[1]) if mi[j]]
        out.update(SE=SE, law=law, dual=[Fr(int(w), sW) for w in wi], B={int(T[idx[j]]): int(B[idx[j]]) for j in range(A.shape[1]) if mi[j]})
    return out


def fmt(o):
    v = o['LB'] if o['LB'] == o['UB'] else (o['LB'], o['UB'])
    ceil = Fr(1, 2) + Fr(1, 2 * o['n'])
    return f"pi* = {v}" + ("  (= ceiling 1/2 + 1/2n)" if v == ceil else "") + f"  ratio 2 - 4pi/3 = {2 - Fr(4, 3) * o['UB'] if o['LB'] == o['UB'] else '?'}"


# ---------------------------------------------------------------- truncation family (G18, G27) by the T016 reduction
def trunc_types(gamma_edges, t):
    from craftsman_T016_qkill import truncation, reach, popcount
    nH, C, M, tri = truncation(gamma_edges, t); nC, nM = len(C), len(M); edges = C + M
    per_tri = []
    for i in range(t):
        b = [1 << (3 * i), 1 << (3 * i + 1), 1 << (3 * i + 2)]
        per_tri.append([0, b[0], b[1], b[2], b[0] | b[1], b[0] | b[2], b[1] | b[2]])
    X = np.array([0], dtype=np.int64)
    for opts in per_tri:
        X = (X[:, None] | np.array(opts, dtype=np.int64)[None, :]).ravel()
    present = [((X >> j) & 1) == 0 for j in range(nC)] + [np.ones(len(X), dtype=bool)] * nM
    cbm = np.zeros(len(X), dtype=np.int64); mb = np.zeros(len(X), dtype=np.int64)
    for j, (a, b) in enumerate(edges):
        sel = np.nonzero(present[j])[0]
        r = reach(nH, edges, [p[sel] for p in present], a, skip=j)
        isb = ((r >> b) & 1) == 0
        if j < nC:
            cbm[sel[isb]] |= 1 << j
        else:
            mb[sel[isb]] |= 1 << (j - nC)
    sizeX = popcount(X); keys = []; ntrees = 0
    fullC = (1 << nC) - 1
    for s in range(nM + 1):
        Ys = np.array([sum(1 << i for i in c) for c in itertools.combinations(range(nM), s)], dtype=np.int64)
        xi = np.nonzero(sizeX == nH - 1 - s)[0]
        if len(xi) == 0 or len(Ys) == 0:
            continue
        XX = np.repeat(xi, len(Ys)); YY = np.tile(Ys, len(xi))
        pres = [((X[XX] >> j) & 1) == 1 for j in range(nC)] + [((YY >> i) & 1) == 1 for i in range(nM)]
        ok = reach(nH, edges, pres, 0) == (1 << nH) - 1
        XX, YY = XX[ok], YY[ok]; ntrees += len(XX)
        good = (~X[XX]) & (~cbm[XX]) & fullC
        keys.append(good | (mb[XX] << nC) | (YY << (nC + nM)))
    keys = np.unique(np.concatenate(keys))
    return nH, nC, nM, ntrees, keys


def price(keys, nC, nM, w):
    """w: integer (or float) weights, rows = nC C-edges then (m, side 0), (m, side 1).  Returns values per type and the
    best halves choice (bitmask over M: 1 = tree copy on side 1)."""
    val = np.zeros(len(keys), dtype=w.dtype); ch = np.zeros(len(keys), dtype=np.int64)
    for j in range(nC):
        val += 2 * w[j] * ((keys >> j) & 1).astype(w.dtype)
    for i in range(nM):
        nb = (1 - ((keys >> (nC + i)) & 1)).astype(w.dtype); inY = ((keys >> (nC + nM + i)) & 1) == 1
        wa, wb = w[nC + 2 * i], w[nC + 2 * i + 1]
        v0 = nb * wa + 2 * wb; v1 = 2 * wa + nb * wb        # tree copy on side 0 / on side 1
        vY = nb * (wa + wb)
        val += np.where(inY, vY, np.maximum(v0, v1))
        ch |= ((~inY) & (v1 > v0)).astype(np.int64) << i
    return val, ch


def column(key, ch, nC, nM):
    col = [2 * ((key >> j) & 1) for j in range(nC)]
    for i in range(nM):
        nb = 1 - ((key >> (nC + i)) & 1)
        if (key >> (nC + nM + i)) & 1:
            col += [nb, nb]
        elif (ch >> i) & 1:
            col += [2, nb]
        else:
            col += [nb, 2]
    return col


def pistar_trunc(name, gamma_edges, t, certf=None):
    t0 = time.time()
    nH, nC, nM, ntrees, keys = trunc_types(gamma_edges, t); n = nH + nM; r = nC + 2 * nM
    cols = {}
    w = np.ones(r)
    for it in range(400):
        val, ch = price(keys, nC, nM, w)
        order = np.argsort(-val)[:40]; added = 0
        for k in order:
            c = (int(keys[k]), int(ch[k]))
            if c not in cols:
                cols[c] = column(c[0], c[1], nC, nM); added += 1
        A = np.array(list(cols.values()), dtype=float).T; k = A.shape[1]
        res = linprog(np.r_[np.zeros(k), -1.0], A_ub=np.hstack([-A, np.ones((r, 1))]), b_ub=np.zeros(r),
                      A_eq=np.r_[np.ones(k), 0.0][None, :], b_eq=[1.0], bounds=[(0, None)] * k + [(None, None)], method='highs-ds')
        pi = -res.fun; w = np.clip(-res.ineqlin.marginals, 0, None)
        if val.max() * 1.0 <= 0 or it > 0 and float(price(keys, nC, nM, w)[0].max()) <= pi + 1e-9:
            break
    lam = np.clip(res.x[:k], 0, None); ckeys = list(cols); Ai = np.array(list(cols.values()), dtype=object).T
    best = None
    for d in (60, 1000, 10**5, 10**7):
        lf = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in lam]; s = sum(lf); lf = [f / s for f in lf]
        LB = min(sum(int(Ai[i, j]) * lf[j] for j in range(k) if lf[j]) for i in range(r))
        wf = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in w]; sw = sum(wf); wf = [f / sw for f in wf]
        L = 1
        for f in wf:
            L = L * f.denominator // gcd(L, f.denominator)
        wi = np.array([int(f * L) for f in wf], dtype=np.int64)
        UB = Fr(int(price(keys, nC, nM, wi)[0].max()), L)          # exact max over ALL (tau, halves)
        if best is None or UB - LB < best[1] - best[0]:
            best = (LB, UB, lf, wf)
        if LB == UB:
            break
    LB, UB, lf, wf = best
    ceil = Fr(1, 2) + Fr(1, 2 * n)
    print(f"{name}: n = {n}; {ntrees} trees of H, {len(keys)} column types (x halves); CG columns {k}, rounds {it + 1}")
    print(f"   pi* in [{LB / 2}, {UB / 2}] {'CERTIFIED' if LB == UB else 'NOT certified'} = {float(LB) / 2:.6f};  ceiling 1/2+1/2n = {ceil};"
          f"  3/8 < pi*: {LB / 2 > Fr(3, 8)};  pi* < 1/2: {UB / 2 < Fr(1, 2)};  ratio 2 - 4pi*/3 = {2 - Fr(4, 3) * LB / 2}  [{time.time()-t0:.0f}s]")
    supp = [(ckeys[j], lf[j]) for j in range(k) if lf[j]]
    print(f"   law: {len(supp)} atoms; weights {dict(Counter(str(x) for _, x in supp))}; dual row weights (C | M sides): "
          f"{dict(Counter(str(x) for x in wf[:nC]))} | {dict(Counter(str(x) for x in wf[nC:]))}")
    hist = Counter()
    for (key, ch), x in supp:
        col = column(key, ch, nC, nM); nbr = (n + 1) - (sum(col[:nC]) // 2 + sum(col[nC:]))     # cotree bridges
        hist[nbr] += x
    print("   mass by number of cotree bridges:", {a: str(b) for a, b in sorted(hist.items())}, flush=True)
    if certf:
        certf.write(json.dumps(dict(name=name, gamma=gamma_edges, n=n, pi_LB=str(LB / 2), pi_UB=str(UB / 2),
                                    law=[[key, ch, str(x)] for (key, ch), x in supp], dual=[str(x) for x in wf])) + "\n")
    return LB / 2, UB / 2


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'named':
        with open('craftsman_T034_pistar_named_certs.jsonl', 'w') as f:
            inst = [("K5/2", 5, list(itertools.combinations(range(5), 2)), []),
                    ("K4 core (prism E(0,0,0))",) + envelope_core(0, 0, 0)]
            for (a, b, c) in [(0, 0, 1), (0, 1, 1), (1, 1, 1), (0, 0, 2), (0, 1, 2), (1, 1, 2), (0, 2, 2), (1, 2, 2), (2, 2, 2), (0, 0, 3),
                              (1, 1, 3), (2, 2, 3), (3, 3, 3), (0, 0, 4), (0, 0, 5), (0, 0, 6), (1, 1, 4), (1, 1, 5), (2, 3, 4)]:
                inst.append((f"E({a},{b},{c})",) + envelope_core(a, b, c))
            for name, n, half, one in inst:
                o = pistar_core(n, half, one, want=True)
                print(f"{name:26s} n={n:2d} trees {o['ntrees']:6d} bridgeless-cotree trees {o['nbridgeless']:5d}  {fmt(o)}", flush=True)
                f.write(json.dumps(dict(name=name, n=n, half=half, one=one, pi_LB=str(o['LB']), pi_UB=str(o['UB']),
                                        law=[[t, str(x)] for t, x in o['law']], dual=[str(x) for x in o['dual']])) + "\n")
    elif mode == 'cv':
        N = int(sys.argv[2]); t0 = time.time(); tab = Counter(); unc = 0; worst = None
        with open(f'craftsman_T034_pistar_cv{N}_certs.jsonl', 'w') as f:
            for p in cv_classes(N):
                Cy, Ch = support(N, p)
                o = pistar_core(N, Cy, Ch, want=True)
                unc += o['LB'] != o['UB']; tab[str(o['UB'])] += 1
                if worst is None or o['UB'] < worst[0]:
                    worst = (o['UB'], p, o['nbridgeless'])
                f.write(json.dumps(dict(N=N, partner=list(p), pi_LB=str(o['LB']), pi_UB=str(o['UB']),
                                        law=[[t, str(x)] for t, x in o['law']], dual=[str(x) for x in o['dual']])) + "\n")
        ceil = Fr(1, 2) + Fr(1, 2 * N)
        print(f"N={N}: {sum(tab.values())} cores C+2M; uncertified {unc}; ceiling 1/2+1/2N = {ceil}; pi* values: "
              + ", ".join(f"{a}: {c}" for a, c in sorted(tab.items(), key=lambda z: Fr(z[0]))) + f"  [{time.time()-t0:.0f}s]")
        print(f"   min pi* = {worst[0]} at chords {worst[1]} (bridgeless-cotree trees: {worst[2]});  below 1/2: "
              f"{sum(c for a, c in tab.items() if Fr(a) < Fr(1, 2))};  at or below 3/8: {sum(c for a, c in tab.items() if Fr(a) <= Fr(3, 8))}", flush=True)
    elif mode == 'trunc':
        K4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
        prism = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
        K33 = [(a, b) for a in range(3) for b in range(3, 6)]
        with open('craftsman_T034_pistar_trunc_certs.jsonl', 'w') as f:
            pistar_trunc("G18 = truncated K4 (reduction)", K4, 4, f)
            pistar_trunc("G27 = truncated prism", prism, 6, f)
            pistar_trunc("G27' = truncated K33", K33, 6, f)
        if len(sys.argv) > 2:      # cross-check of the reduction: G18 by full enumeration of the simple trees of G
            from craftsman_T016_qkill import truncation
            nH, C, M, tri = truncation(K4, 4)
            one = []
            for i, (a, b) in enumerate(M):
                one += [(a, nH + i), (nH + i, b)]
            o = pistar_core(nH + len(M), C, one)
            print(f"G18 by full enumeration ({o['ntrees']} simple trees of G): {fmt(o)}")
