"""CRAFTSMAN T020: exact p*(G) for the Q-counterexample graphs of T019 (G = truncation H of a cubic Gamma, the perfect
matching M of original edges DOUBLED and SUBDIVIDED once; n = 27 for Gamma = prism or K33, n = 18 for K4).

Reduction (proven in the turn).  Vertices of G: the 3t vertices of H and one middle vertex w_m per M-edge m = ab;
edges: the C-edges (triangles, single) and the segments a-w_m, w_m-b (each double).  An even R with G-R connected has
R-degree 0 or 2 everywhere, so R = (Z, digons):  Z an even subgraph of H (an M-edge of Z = one copy of both segments),
and for some M-edges m not in Z ONE of the two segments taken twice (a digon), at an end not on Z.
G - R is connected  iff  H - (C-edges of Z) - (M-edges carrying a digon) is connected.
Adding a digon never loses a hit, so only the MAXIMAL digon sets are needed (all side choices).
p*(G) = max over laws on valid R of min over all 4-cuts S of Pr[R meets delta(S)].
4-cuts: brute force over all 2^(n-1) vertex sets (chunked).  LP: column generation with exhaustive pricing over the
maximal family; final certificate in exact integers: rational primal law -> LB = min over ALL 4-cuts; rational dual
weights -> UB = max over ALL maximal valid R.  LB == UB proves the value.
Cross-check of the reduction: for Gamma = K4 (n = 18) the value is compared with craftsman_T011_core.pstar (full
enumeration of the 2^19 even subgraphs of G).
Usage: python3 craftsman_T020_pstar27.py K4|prism|K33 [check]
"""
import sys, itertools, time
from fractions import Fraction as Fr
from math import gcd
import numpy as np
from scipy.optimize import linprog
from craftsman_T011_core import cycle_space, pstar
from craftsman_T016_qkill import truncation

U = np.uint64


def four_cuts(n, slots, mult, chunk=1 << 20):
    """slots: list of (u,v); returns edge-slot masks (python ints) of all cuts of size 4 (S not containing n-1)"""
    out = []; mn = 99
    for lo in range(0, 1 << (n - 1), chunk):
        S = np.arange(lo, min(lo + chunk, 1 << (n - 1)), dtype=np.int64)
        em = np.zeros(len(S), dtype=np.int64); sz = np.zeros(len(S), dtype=np.int8)
        for k, (u, v) in enumerate(slots):
            b = ((S >> u) ^ (S >> v)) & 1
            em |= b << k; sz += (b * mult[k]).astype(np.int8)
        if lo == 0:
            sz[0] = 99
        mn = min(mn, int(sz.min()))
        t = sz == 4
        out.append(np.stack([S[t], em[t]], axis=1))
    out = np.vstack(out)
    return mn, out[:, 0], out[:, 1]


def family(gamma, t):
    nH, C, M, tri = truncation(gamma, t)
    nC, nM = len(C), len(M); edgesH = C + M
    Zs = cycle_space(nH, edgesH)
    cols = []
    for Z in Zs:
        Z = int(Z)
        deg = [0] * nH
        for j, (a, b) in enumerate(edgesH):
            if (Z >> j) & 1:
                deg[a] += 1; deg[b] += 1
        assert all(d in (0, 2) for d in deg)                       # H is cubic
        base = Z & ((1 << nC) - 1)
        cand = []; sides = []
        for i, (a, b) in enumerate(M):
            if (Z >> (nC + i)) & 1:
                base |= (1 << (nC + 2 * i)) | (1 << (nC + 2 * i + 1))
            else:
                s = [nC + 2 * i + k for k, v in enumerate((a, b)) if deg[v] == 0]
                if s:
                    cand.append(i); sides.append(s)
        # adjacency of H - (C-edges of Z)
        adj0 = [0] * nH
        for j, (a, b) in enumerate(C):
            if not (Z >> j) & 1:
                adj0[a] |= 1 << b; adj0[b] |= 1 << a
        k = len(cand); valid = [False] * (1 << k)
        candset = set(cand)
        fixedM = [M[i] for i in range(nM) if i not in candset]
        for D in range(1 << k):
            adj = adj0[:]
            for (a, b) in fixedM:
                adj[a] |= 1 << b; adj[b] |= 1 << a
            for q, i in enumerate(cand):
                if not (D >> q) & 1:
                    a, b = M[i]; adj[a] |= 1 << b; adj[b] |= 1 << a
            seen = 1; stack = [0]
            while stack:
                v = stack.pop(); nb = adj[v] & ~seen; seen |= nb
                while nb:
                    bb = nb & -nb; stack.append(bb.bit_length() - 1); nb ^= bb
            valid[D] = seen == (1 << nH) - 1
        if not valid[0]:
            continue
        for D in range(1 << k):
            if valid[D] and not any((not (D >> q) & 1) and valid[D | (1 << q)] for q in range(k)):
                ch = [sides[q] for q in range(k) if (D >> q) & 1]
                for pick in itertools.product(*ch):
                    r = base
                    for s in pick:
                        r |= 1 << s
                    cols.append(r)
    cols = np.unique(np.array(cols, dtype=np.int64))
    # G itself
    n = nH + nM
    slots = list(C); mult = [1] * nC
    for i, (a, b) in enumerate(M):
        slots += [(a, nH + i), (nH + i, b)]; mult += [2, 2]
    return n, slots, mult, cols, len(Zs)


def solve(cuts, cols, t0):
    """column generation; returns (LB, UB, law)"""
    r = len(cuts); rng = np.random.default_rng(20)
    act = set(rng.choice(len(cols), size=min(len(cols), 3000), replace=False).tolist())
    it = 0
    while True:
        it += 1
        idx = np.array(sorted(act)); sub = cols[idx]
        A = ((sub[None, :] & cuts[:, None]) != 0).astype(float)             # rows cuts
        Aub = np.hstack([-A, np.ones((r, 1))]); Aeq = np.hstack([np.ones((1, len(idx))), np.zeros((1, 1))])
        c = np.zeros(len(idx) + 1); c[-1] = -1
        res = linprog(c, A_ub=Aub, b_ub=np.zeros(r), A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * len(idx) + [(None, None)], method='highs-ds')
        assert res.status == 0
        val = -res.fun; w = np.clip(-res.ineqlin.marginals, 0, None); mu = np.clip(res.x[:-1], 0, None)
        score = np.zeros(len(cols))
        for i in np.nonzero(w > 1e-12)[0]:
            score += w[i] * ((cols & cuts[i]) != 0)
        best = score.max()
        print(f"   CG round {it}: {len(idx)} columns, LP value {val:.9f}, best reduced column {best:.9f}  [{time.time()-t0:.0f}s]", flush=True)
        if best <= val + 1e-9:
            break
        order = np.argsort(-score)[:400]
        act.update(int(j) for j in order if score[j] > val + 1e-9)
    # exact certificate
    out = None
    for d in (60, 1000, 10**5, 10**7, 10**9):
        muF = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in mu]; s = sum(muF)
        hit = np.zeros(r, dtype=object)
        for j, f in zip(idx, muF):
            if f:
                hit = hit + np.array([f if (int(cols[j]) & int(cu)) else 0 for cu in cuts], dtype=object)
        LB = min(hit) / s
        wF = [Fr(float(v)).limit_denominator(d) if v > 1e-9 else Fr(0) for v in w]; sw = sum(wF)
        Lw = 1
        for f in wF:
            Lw = Lw * f.denominator // gcd(Lw, f.denominator)
        sc = np.zeros(len(cols), dtype=np.int64)
        for i, f in enumerate(wF):
            if f:
                sc += int(f * Lw) * ((cols & cuts[i]) != 0)
        UB = Fr(int(sc.max()), int(sw * Lw))
        if out is None or UB - LB < out[1] - out[0]:
            out = (LB, UB, [(int(cols[j]), f / s) for j, f in zip(idx, muF) if f], [(int(cuts[i]), f / sw) for i, f in enumerate(wF) if f])
        if LB == UB:
            break
    return out


if __name__ == '__main__':
    name = sys.argv[1]
    G = {'K4': (list(itertools.combinations(range(4), 2)), 4),
         'prism': ([(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)], 6),
         'K33': ([(i, 3 + j) for i in range(3) for j in range(3)], 6)}[name]
    t0 = time.time()
    n, slots, mult, cols, nZ = family(*G)
    print(f"Gamma = {name}: G has n = {n} vertices, {sum(mult)} edges; {nZ} even subgraphs of H; {len(cols)} maximal valid R (as slot sets)  [{time.time()-t0:.0f}s]", flush=True)
    mn, S, cuts = four_cuts(n, slots, mult)
    print(f"   edge connectivity {mn}; number of 4-cuts (singletons included): {len(cuts)}  [{time.time()-t0:.0f}s]", flush=True)
    LB, UB, law, dual = solve(cuts, cols, t0)
    print(f"   p*(G): LB = {LB}, UB = {UB}  ({float(LB):.6f}, {float(UB):.6f});  certified exactly: {LB == UB};  2 - p* = {2 - LB if LB == UB else None}")
    print(f"   support of the law: {len(law)} R's; dual: {len(dual)} cuts with weight; sizes |S| of the dual cuts: "
          f"{sorted(bin(int(S[list(cuts).index(c)])).count('1') for c, _ in dual)}")
    print(f"   H(1/2) holds on G: {LB >= Fr(1, 2)};  H(2/3): {LB >= Fr(2, 3)}", flush=True)
    if len(sys.argv) > 2:
        E = []
        for (u, v), mu_ in zip(slots, mult):
            E += [(min(u, v), max(u, v))] * mu_
        r = pstar(n, E)
        print(f"   cross-check, full enumeration (craftsman_T011_core.pstar): LB = {r[0]}, UB = {r[1]}, {r[2]} 4-cuts, {r[3]} valid R;  agrees: {r[0] == LB and r[1] == UB}")
