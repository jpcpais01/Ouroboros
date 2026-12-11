"""SKEPTIC T016 audit (exact, independent code).
A. HERETIC T014 sec.1: ECR2(G;a,b) <= 5/16 on the n=8 graph, with the weights y typed from the TURN TEXT (not from an LP);
   exact primal too (value == 5/16?), 4-edge-connectivity, 'a,b in no common 4-cut'.
B. HERETIC Chain Law: state classification X / Z_k / Z_0 verified by brute force on K5 with a vertex replaced by a chain (L=1..4)
   and exact minimum of Pr[X] subject to marginals >= 1/3 on chain copies and end edges only (the hypothesis of the law).
C. INTUITIONIST Lemma U on graphs whose cotree is often DISCONNECTED: for every spanning tree T and every edge f of K=G-T,
   fraction of Z(K) containing f  ==  1/2 if f is not a bridge of K, 0 if it is; and Pr[hit S | T] == 1-(t_S+beta_S)/4.
D. craftsman_T011_core.valid_R / tight_cuts versus naive enumeration of all 2^m edge subsets (n<=7 multigraphs)."""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

def comps(n, edges):
    par = list(range(n))
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for u, v in edges: par[find(u)] = find(v)
    return len({find(v) for v in range(n)})

def valid_naive(n, E):
    out = []
    for R in range(1 << len(E)):
        deg = [0] * n; rest = []
        for i, (u, v) in enumerate(E):
            if (R >> i) & 1: deg[u] ^= 1; deg[v] ^= 1
            else: rest.append((u, v))
        if not any(deg) and comps(n, rest) == 1: out.append(R)
    return out

def cutsize(E, S): return sum(((S >> u) & 1) != ((S >> v) & 1) for u, v in E)

def partA():
    print("== A. Heretic's ECR2' counterexample")
    E = [(0, 1), (0, 1), (0, 2), (0, 7), (1, 6), (1, 7), (6, 7), (2, 7), (2, 3), (2, 3), (3, 4), (3, 4), (4, 5), (4, 5), (5, 6), (5, 6)]
    n = 8; a, ap, b = 0, 1, 7
    deg = [0] * n
    for u, v in E: deg[u] += 1; deg[v] += 1
    print(" degrees", deg, " min cut", min(cutsize(E, S) for S in range(1, 1 << (n - 1))))
    common = [S for S in range(1, 1 << (n - 1)) if cutsize(E, S) == 4 and all(((S >> E[i][0]) & 1) != ((S >> E[i][1]) & 1) for i in (a, b))]
    print(" 4-cuts containing both a and b:", len(common))
    Rs = [R for R in valid_naive(n, E) if (R >> a) & 1 and not (R >> b) & 1]
    print(" admissible R:", len(Rs))
    y = {1: Fr(3, 16), 3: Fr(3, 16), 4: Fr(1, 16), 6: Fr(1, 16)}       # a', 07, 16, 67
    for i in range(8, 16): y[i] = Fr(1, 16)                              # 8 chain copies ; 02 (idx 2), 17 (idx 5): 0
    assert sum(y.values()) == 1
    best = max(sum(w for i, w in y.items() if (R >> i) & 1) for R in Rs)
    print(" max_R y(R) =", best, " (claim 5/16)")
    # primal: is the value exactly 5/16 ?  exact check of a rationalised LP solution
    rows = [f for f in range(len(E)) if f not in (a, b)]
    A = np.array([[float((R >> f) & 1) for R in Rs] for f in rows])
    res = linprog([0] * len(Rs) + [-1], A_ub=np.hstack([-A, np.ones((len(rows), 1))]), b_ub=np.zeros(len(rows)),
                  A_eq=[[1] * len(Rs) + [0]], b_eq=[1], bounds=[(0, None)] * len(Rs) + [(None, None)], method='highs-ds')
    mu = [Fr(float(v)).limit_denominator(64) for v in res.x[:-1]]
    assert sum(mu) == 1 and min(mu) >= 0
    print(" primal (exact, rationalised law): min marginal =", min(sum(m for m, R in zip(mu, Rs) if (R >> f) & 1) for f in rows))

def chain_graph(L):
    """K5 on {r1,r2,r3,r4} + vertex replaced by chain w_0..w_L ; e1,e2 at w_0 ; e3,e4 at w_L"""
    E = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    w = list(range(4, 5 + L))
    ends = [(0, w[0]), (1, w[0]), (2, w[-1]), (3, w[-1])]
    E += ends
    dig = []
    for k in range(L):
        dig.append((len(E), len(E) + 1)); E += [(w[k], w[k + 1])] * 2
    return 5 + L, E, [6, 7, 8, 9], dig

def partB():
    print("== B. Chain Law")
    for L in (1, 2, 3, 4):
        n, E, ends, dig = chain_graph(L)
        assert min(cutsize(E, S) for S in range(1, 1 << (n - 1))) == 4
        Rs = valid_naive(n, E); cls = []; bad = 0
        for R in Rs:
            inR = lambda i: (R >> i) & 1
            dk = [inR(p) + inR(q) for p, q in dig]; e = [inR(i) for i in ends]
            if all(t == 1 for t in dk) and e[0] + e[1] == 1 and e[2] + e[3] == 1: cls.append('X')
            elif sum(dk) == 2 and dk.count(2) == 1 and sum(e) == 0: cls.append('Z%d' % (dk.index(2) + 1))
            elif sum(dk) == 0 and e in ([1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 0, 0]): cls.append('Z0' + {2: 'a', 0: ''}[sum(e)] + ('12' if e[0] else '34' if e[2] else ''))
            else: bad += 1; cls.append('?')
        # min Pr[X] s.t. marginals >= 1/3 on chain copies and end edges only
        idx = ends + [i for p in dig for i in p]
        A = np.array([[-float((R >> f) & 1) for R in Rs] for f in idx])
        c = np.array([1.0 if t == 'X' else 0.0 for t in cls])
        res = linprog(c, A_ub=A, b_ub=-np.ones(len(idx)) / 3, A_eq=[[1] * len(Rs)], b_eq=[1], bounds=[(0, None)] * len(Rs), method='highs-ds')
        print(f" L={L}: valid R {len(Rs)}, unclassified {bad}, states {sorted(set(cls))}; min Pr[X] = {res.fun:.6f}  law: {max(0, 2/3 - 2/(3*L)):.6f}")

def spanning_trees(n, E):
    m = len(E)
    for T in itertools.combinations(range(m), n - 1):
        if comps(n, [E[i] for i in T]) == 1: yield T

def bridges(n, edges_idx, E):
    out = []
    base = comps(n, [E[i] for i in edges_idx])
    for f in edges_idx:
        if comps(n, [E[i] for i in edges_idx if i != f]) > base: out.append(f)
    return out

def partC():
    print("== C. Lemma U, including disconnected cotrees")
    graphs = {
        "K5": (5, list(itertools.combinations(range(5), 2))),
        "octahedron": (6, [(i, j) for i in range(6) for j in range(i + 1, 6) if j - i != 3]),
        "doubled C5": (5, [(i, (i + 1) % 5) for i in range(5)] * 2),
        "K5 with v->doubled pair (n=6)": (6, [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 4), (0, 4), (1, 5), (2, 5), (3, 5), (3, 4), (4, 5)]),
        "prism 2x": (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)] + [(0, 3), (1, 4), (2, 5)] * 2),
    }
    for name, (n, E) in graphs.items():
        m = len(E); deg = [0] * n
        for u, v in E: deg[u] += 1; deg[v] += 1
        if set(deg) != {4} or min(cutsize(E, S) for S in range(1, 1 << (n - 1))) < 4: print("  skip", name, deg); continue
        cuts = [S for S in range(1, 1 << (n - 1)) if cutsize(E, S) == 4]
        ntree = ndisc = 0; devE = devS = 0
        for T in spanning_trees(n, E):
            ntree += 1
            K = [i for i in range(m) if i not in T]
            ck = comps(n, [E[i] for i in K]); ndisc += ck > 1
            br = set(bridges(n, K, E))
            # cycle space of K by brute force over subsets of K
            Z = []
            for r in range(1 << len(K)):
                dg = [0] * n
                for j, i in enumerate(K):
                    if (r >> j) & 1: dg[E[i][0]] ^= 1; dg[E[i][1]] ^= 1
                if not any(dg): Z.append({K[j] for j in range(len(K)) if (r >> j) & 1})
            assert len(Z) == 1 << (len(K) - n + ck)
            for f in K:
                fr = Fr(sum(f in z for z in Z), len(Z))
                devE += fr != (0 if f in br else Fr(1, 2))
            for S in cuts:
                dl = [i for i in range(m) if ((S >> E[i][0]) & 1) != ((S >> E[i][1]) & 1)]
                t = sum(i in T for i in dl); beta = sum(i in br for i in dl)
                hit = Fr(sum(any(i in z for i in dl) for z in Z), len(Z))
                devS += hit != 1 - Fr(t + beta, 4)
        print(f"  {name}: trees {ntree}, with disconnected cotree {ndisc}, edge-marginal violations {devE}, cut-formula violations {devS}")

def partD():
    print("== D. craftsman_T011_core.valid_R / tight_cuts vs naive")
    import craftsman_T011_core as CC
    tests = {
        "K5": (5, list(itertools.combinations(range(5), 2))),
        "octahedron": (6, [(i, j) for i in range(6) for j in range(i + 1, 6) if j - i != 3]),
        "prism 2x": (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)] + [(0, 3), (1, 4), (2, 5)] * 2),
        "doubled C5": (5, [(i, (i + 1) % 5) for i in range(5)] * 2),
        "Heretic n=8": (8, [(0, 1), (0, 1), (0, 2), (0, 7), (1, 6), (1, 7), (6, 7), (2, 7), (2, 3), (2, 3), (3, 4), (3, 4), (4, 5), (4, 5), (5, 6), (5, 6)]),
    }
    for name, (n, E) in tests.items():
        mine = sorted(valid_naive(n, E)); his = sorted(int(v) for v in CC.valid_R(n, E))
        S, em = CC.tight_cuts(n, E)
        mycuts = sorted((S0, sum(1 << k for k, (u, v) in enumerate(E) if ((S0 >> u) & 1) != ((S0 >> v) & 1))) for S0 in range(1, 1 << (n - 1)) if cutsize(E, S0) == 4)
        hiscuts = sorted((int(s), int(e)) for s, e in zip(S, em))
        LB, UB, k1, k2 = CC.pstar(n, E)
        print(f"  {name}: valid R naive {len(mine)} core {len(his)} equal {mine == his}; tight cuts naive {len(mycuts)} core {len(hiscuts)} equal {mycuts == hiscuts}; p* in [{LB},{UB}]")
    # certify_maxmin on a matrix game with known value (rock-paper-scissors shifted: value 1) and a degenerate one
    A = np.array([[2, 0, 1], [1, 2, 0], [0, 1, 2]]); print("  certify_maxmin RPS-like (true value 1):", CC.certify_maxmin(A)[:2])
    A = np.array([[1, 0], [0, 1], [1, 1]]); print("  certify_maxmin (true value 1/2):", CC.certify_maxmin(A)[:2])
    A = np.array([[3, 1, 0], [0, 1, 3]]); print("  certify_maxmin (true value 3/2):", CC.certify_maxmin(A)[:2])

if __name__ == "__main__":
    for p in (sys.argv[1] if len(sys.argv) > 1 else "ABCD"):
        {"A": partA, "B": partB, "C": partC, "D": partD}[p]()
