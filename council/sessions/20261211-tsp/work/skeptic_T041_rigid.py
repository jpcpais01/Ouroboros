# SKEPTIC T041: independent attack on the smallest "rigid core" of CRAFTSMAN T040 (N=12) + necklace lower bound.
# Shares no code with craftsman_T034_*.  Exact enumeration; LPs in float (HiGHS), values to be read as floats.
import itertools, sys
import numpy as np
from scipy.optimize import linprog

def conn(n, edges):
    p = list(range(n))
    def f(a):
        while p[a] != a:
            p[a] = p[p[a]]; a = p[a]
        return a
    c = n
    for a, b in edges:
        ra, rb = f(a), f(b)
        if ra != rb:
            p[ra] = rb; c -= 1
    return c == 1

def rigid():
    n = 12
    half = [(i, (i + 1) % 9) for i in range(9)] + [(9, 10), (10, 11), (9, 11)]
    chains = [(0, 9), (1, 10), (5, 11), (2, 6), (3, 7), (4, 8)]
    E = half + chains
    x = [0.5] * 12 + [1.0] * 6
    # subtour check by brute force over all cuts
    mn = min(sum(x[i] for i, (a, b) in enumerate(E) if ((S >> a) & 1) != ((S >> b) & 1)) for S in range(1, 2 ** n - 1))
    print("min cut of x:", mn, " degrees:", [sum(x[i] for i, e in enumerate(E) if v in e) for v in range(n)])
    odd3 = [S for S in range(1, 2 ** (n - 1)) if all(((S >> a) & 1) == ((S >> b) & 1) for a, b in half)
            and sum(((S >> a) & 1) != ((S >> b) & 1) for a, b in chains) == 3]
    print("3-chain cuts (sets, bitmask):", odd3)
    # perfect matchings of the cubic graph
    PM = []
    def rec(used, cur):
        v = next((u for u in range(n) if not (used >> u) & 1), None)
        if v is None:
            PM.append(tuple(cur)); return
        for i, (a, b) in enumerate(E):
            if v in (a, b):
                w = b if a == v else a
                if not (used >> w) & 1:
                    rec(used | (1 << v) | (1 << w), cur + [i])
    rec(0, [])
    good = [N for N in PM if conn(n, [E[i] for i in range(18) if not (i in N and i < 12)])]
    print("perfect matchings:", len(PM), " good (H - (N minus M) connected):", len(good))
    # t = min max_e Pr[e in N] over laws on good N
    def lp(cols, rhs_coef):
        # min rho : sum lam col <= rho*rhs_coef, sum lam = 1
        m = len(cols)
        A = np.zeros((18, m + 1)); 
        for j, c in enumerate(cols): A[:, j] = c
        A[:, m] = -np.array(rhs_coef)
        r = linprog(c=[0] * m + [1], A_ub=A, b_ub=np.zeros(18), A_eq=[[1] * m + [0]], b_eq=[1], bounds=[(0, None)] * (m + 1), method="highs")
        return r.fun
    cols = [[1 if i in N else 0 for i in range(18)] for N in good]
    print("t  (least max_e Pr[e in N], good N) =", lp(cols, [1] * 18), "  [CNP iff 1/3]")
    cols = [[1 if i in N else 0 for i in range(18)] for N in PM]
    print("   same over ALL perfect matchings  =", lp(cols, [1] * 18))
    colsPM = [[(0 if i in N else 1) if i < 12 else (2 if i in N else 1) for i in range(18)] for N in good]
    print("rho_PM (matching tours F_N, any law) =", lp(colsPM, x))
    # all tours: half-edges 0,1,2 ; chains 1,2 forced by parity
    tours = []; toursZ = []
    hv = [[i for i, e in enumerate(half) if v in e] for v in range(n)]
    for h in itertools.product((0, 1, 2), repeat=12):
        par = [(h[hv[v][0]] + h[hv[v][1]]) & 1 for v in range(n)]
        if any(par[a] != par[b] for a, b in chains): continue
        if not conn(n, [half[i] for i in range(12) if h[i]] + chains): continue
        col = list(h) + [1 if par[a] else 2 for a, b in chains]
        tours.append(col)
        if max(h) <= 1: toursZ.append(col)
    print("tours (half-edge mult<=2, chains single/doubled):", len(tours), "  without doubled half-edge:", len(toursZ))
    print("rho_inf =", lp(tours, x), "   rho_Z (no doubled half-edge) =", lp(toursZ, x))
    noomit = [c for c in toursZ if False]
    sys.stdout.flush()

def necklace(r, twist, link):
    n = 4 * r
    a = lambda k: 4 * (k % r); b = lambda k: 4 * (k % r) + 1; c = lambda k: 4 * (k % r) + 2; d = lambda k: 4 * (k % r) + 3
    rails = [(b(k), c(k)) for k in range(r)] + [(a(k), d(k)) for k in range(r)]
    rungs = [(a(k), b(k)) for k in range(r)] + [(c(k), d(k)) for k in range(r)]
    ch = []
    for k in range(r):
        if k == r - 1 and twist: ch += [(c(k), a(0)), (d(k), b(0))]
        else: ch += [(c(k), b(k + 1)), (d(k), a(k + 1))]
    cost_ch = [(r - 2) if i // 2 == link else 0 for i in range(2 * r)]
    best = None
    for h in itertools.product((0, 1, 2), repeat=2 * r):
        base = sum(h)
        if best is not None and base + 2 * (r - 2) >= best + 0: 
            pass
        for m in itertools.product((1, 2), repeat=2 * r):
            cst = base + sum(cc * mm for cc, mm in zip(cost_ch, m))
            if best is not None and cst >= best: continue
            deg = [0] * n
            for (u, v), mu in zip(rails, h): deg[u] += mu; deg[v] += mu
            for (u, v), mu in zip(ch, m): deg[u] += mu; deg[v] += mu
            if any((deg[u] - deg[v]) & 1 for u, v in rungs): continue
            # rungs are free: odd parity -> 1 copy, even -> 2 copies (best for connectivity)
            ed = [e for e, mu in zip(rails, h) if mu] + ch + rungs
            if conn(n, ed): best = cst
    return best

if __name__ == "__main__":
    rigid()
    for r in (3, 4):
        for tw in (0, 1):
            for link in (0, r - 1):
                v = necklace(r, tw, link)
                print(f"necklace r={r} twist={tw} costly link={link}: min tour cost = {v}, c.x = {3*r-4}, claimed 4r-6 = {4*r-6}")
                sys.stdout.flush()
