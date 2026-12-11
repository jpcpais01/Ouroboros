"""CRAFTSMAN T034: VISIONARY T030, test of "h == 0  <=>  rho_CV = 1" on the half-integral cores C + 2M.

For a core x (N vertices) and a root u:
  L(u) = { tight S in V-u, |S| >= 2, crossed by no tight subset of V-u } + singletons + {V-u}      (laminar)
  x is CYCLIC at u iff for every non-singleton S in L the children S_1..S_k and the outside o form a cycle of weights 1
     (o - S_1 - ... - S_k - o, all other weights 0).   [k = 2 is automatic; a failure is a 'degree piece'.]
  Classes of S: gamma_0 = E(o,S_1) = I_1^S, gamma_j = E(S_j,S_{j+1}), gamma_k = E(S_k,o) = I_2^S  (a 1-edge or two 1/2-edges).
  S (not the top) is VERTEX-FREE iff no child is a singleton.  For such S a CONFIGURATION is (e_0..e_k), e_j in gamma_j, with
     e_{j-1}, e_j in different end classes of S_j (j = 1..k)   and   e_0, e_k in different outer classes of S (in its parent).
  h_S = 0 iff some law on configurations has uniform marginals on every class (exact LP, certify_maxmin); else h_S = 1.
  (In the non-degenerate half-integral case the configurations are forced and this is the VISIONARY's holonomy bit.)
Compared with rho_CV(x) = rho_1 (exact, craftsman_T020_rhoinf.rho mode 'gen', theta = 0) and rho_inf.
Usage: python3 craftsman_T034_holonomy.py N [N ...] [ham]     (ham: decide rho_CV = 1 by exact Hamiltonian-hull membership; fast)
"""
import sys, time, itertools
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
from craftsman_T011_core import tight_cuts, certify_maxmin
from craftsman_T011_cv_hunt import graph
from craftsman_T020_rhoinf import cv_classes, support, rho


def hierarchy(N, wt, tight, u):
    """wt: dict edge -> 2x (1 or 2).  tight: list of frozensets (subsets of V, one side each).  Returns None if not cyclic,
    else list of (S, ordered children, classes)"""
    V = frozenset(range(N)); top = V - {u}
    T = set()
    for S in tight:
        S = S if u not in S else V - S
        if 2 <= len(S) <= N - 2:
            T.add(S)
    Tl = list(T)
    def crosses(A, B):
        return bool(A & B) and bool(A - B) and bool(B - A)
    L = [S for S in Tl if not any(crosses(S, B) for B in Tl)]
    L = L + [frozenset([v]) for v in top] + [top]
    L = sorted(set(L), key=len)
    children = {S: [] for S in L}; parent = {}
    for i, S in enumerate(L):
        for P in L[i + 1:]:
            if S < P:
                parent[S] = P; children[P].append(S); break
    def w(A, B):
        return sum(c for (a, b), c in wt.items() if (a in A and b in B) or (a in B and b in A))
    order = {}
    for S in L:
        ch = children[S]
        if len(S) == 1:
            continue
        if sum(len(c) for c in ch) != len(S):
            return None
        o = V - S; nodes = [o] + ch
        # must be a cycle with weights 2 (= x-mass 1) between consecutive nodes
        nb = {i: [j for j in range(len(nodes)) if j != i and w(nodes[i], nodes[j]) > 0] for i in range(len(nodes))}
        if any(len(nb[i]) != 2 or any(w(nodes[i], nodes[j]) != 2 for j in nb[i]) for i in nb):
            if len(nodes) == 3 and all(w(nodes[i], nodes[j]) == 2 for i in range(3) for j in range(i)):
                pass
            else:
                return None
        seq = [0, nb[0][0]]
        while len(seq) < len(nodes):
            nxt = [j for j in nb[seq[-1]] if j != seq[-2]]
            if not nxt or nxt[0] in seq:
                return None
            seq.append(nxt[0])
        order[S] = [nodes[i] for i in seq[1:]]
    return L, order, parent, top


def classes(wt, S, ch, V):
    o = V - S; seq = [o] + ch + [o]; out = []
    for j in range(len(ch) + 1):
        A, B = seq[j], seq[j + 1]
        if j == 0:
            out.append([e for e in wt if (e[0] in ch[0]) != (e[1] in ch[0]) and (e[0] in o or e[1] in o)])
        elif j == len(ch):
            out.append([e for e in wt if (e[0] in ch[-1]) != (e[1] in ch[-1]) and (e[0] in o or e[1] in o)])
        else:
            out.append([e for e in wt if (e[0] in A and e[1] in B) or (e[0] in B and e[1] in A)])
    return out


def holonomy(N, wt, H):
    """returns (#vertex-free sets, #with h = 1, #degenerate vertex-free sets)"""
    L, order, parent, top = H; V = frozenset(range(N)); nvf = 0; nh1 = 0; ndeg = 0
    endcl = {}
    for S in order:
        cl = classes(wt, S, order[S], V); endcl[S] = (set(cl[0]), set(cl[-1]))
    for S in order:
        if S == top or any(len(c) == 1 for c in order[S]):
            continue
        nvf += 1; ch = order[S]; cl = classes(wt, S, ch, V); P = parent[S]
        def outer(e):                       # the neighbour node of S in P's cycle that the far end of e lies in
            far = e[0] if e[1] in S else e[1]
            for c in order[P]:
                if far in c:
                    return c
            return 'o'
        configs = []
        for cfg in itertools.product(*cl):
            ok = outer(cfg[0]) != outer(cfg[-1])
            for j, C in enumerate(ch):
                I1, I2 = endcl[C]; a, b = cfg[j], cfg[j + 1]
                assert (a in I1) != (a in I2) and (b in I1) != (b in I2)
                ok &= (a in I1) != (b in I1)
            if ok:
                configs.append(cfg)
        deg = any(len(endcl[C][0] & set(cl[j])) != 1 for j, C in enumerate(ch) if len(cl[j]) == 2)
        ndeg += deg
        rows = [(j, e) for j in range(len(cl)) if len(cl[j]) == 2 for e in cl[j]]
        if not configs:
            nh1 += 1; continue
        if rows:
            A = np.array([[1 if cfg[j] == e else 0 for cfg in configs] for (j, e) in rows], dtype=np.int64)
            LB, UB = certify_maxmin(A)[:2]
            assert LB == UB
            nh1 += LB < Fr(1, 2)
    return nvf, nh1, ndeg


if __name__ == '__main__':
    HAM = 'ham' in sys.argv
    if HAM:
        from craftsman_T034_matchcensus import perfect_matchings, connected
        from craftsman_T020_rhoinf import certify_minmax
    for N in map(int, [a for a in sys.argv[1:] if a != 'ham']):
        t0 = time.time(); tab = Counter(); ex = {}
        for p in cv_classes(N):
            Cy, Ch = support(N, p)
            wt = {(min(a, b), max(a, b)): 1 for a, b in Cy}; wt.update({(min(a, b), max(a, b)): 2 for a, b in Ch})
            S, em = tight_cuts(N, graph(p, N))
            tight = [frozenset(v for v in range(N) if (int(s) >> v) & 1) for s in S]
            rinf = rho(N, p, 'inf')
            if HAM:                              # rho_CV = 1 <=> x in the hull of the Hamiltonian cycles of the support (exact)
                E = list(Cy) + list(Ch); cols = []
                for Nm in perfect_matchings(N, E):
                    if connected(N, E, set(Nm)):
                        cols.append([(2 if k < N else 1) * (k not in Nm) for k in range(len(E))])
                if cols:
                    lb, ub = certify_minmax(np.array(cols, dtype=np.int64).T)[:2]
                    assert ub == 1 or lb > 1, (lb, ub)
                    r1 = (Fr(1), Fr(1)) if ub == 1 else (lb, lb)          # lb is only a lower bound of the Hamiltonian value
                else:
                    r1 = (Fr(99), Fr(99))
            else:
                r1 = rho(N, p, 'gen', Fr(0))
            assert r1[0] == r1[1] and rinf[0] == rinf[1]
            kinds = set()
            for u in range(N):
                H = hierarchy(N, wt, tight, u)
                if H is None:
                    kinds.add('not cyclic'); continue
                nvf, nh1, ndeg = holonomy(N, wt, H)
                kinds.add('h=0' if nh1 == 0 else 'h=1')
                tab[('root', 'cyclic', 'h==0' if nh1 == 0 else 'some h=1', 'rho_CV=1' if r1[0] == 1 else 'rho_CV>1')] += 1
            key = ('core', 'cyclic at all roots' if 'not cyclic' not in kinds else ('cyclic at some root' if len(kinds) > 1 else 'never cyclic'),
                   'h==0 at some root' if 'h=0' in kinds else ('h=1 at every cyclic root' if 'h=1' in kinds else '-'),
                   'h mixed over roots' if {'h=0', 'h=1'} <= kinds else '',
                   'rho_CV=1' if r1[0] == 1 else 'rho_CV>1', 'rho_inf=1' if rinf[0] == 1 else 'rho_inf>1')
            tab[key] += 1; ex.setdefault(key, (p, str(r1[0]) if not HAM or r1[0] == 1 else '>1', str(rinf[0])))
        print(f"N={N}  [{time.time()-t0:.0f}s]")
        for k, c in sorted(tab.items(), key=str):
            print("   ", c, " ".join(x for x in k if x), ("  e.g. " + str(ex[k])) if k in ex else "", flush=True)
