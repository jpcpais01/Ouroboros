"""VISIONARY opening-round test: the 'tight-cut crossing' LP.
For a subtour point x (support graph G), enumerate connected Eulerian spanning multigraphs F in supp(x)
(edge multiplicities 0,1,2) and solve
   rho_T(x)  = min rho : exists distribution p on F with E|F cap delta(S)| <= 2 rho  for every x-tight set S
   rho_N(x)  = same with S ranging over singletons only  (node-weighted costs c_uv = y_u + y_v)
   rho_CV(x) = min rho : E[1_F] <= rho x   (Carr-Vempala dominance)
Claim (see turn): rho_T(x) = sup{ OPT(c)/LP(c) : x LP-optimal for c } <= rho_CV(x).
"""
import itertools, sys
import numpy as np
from scipy.optimize import linprog

def tours(n, edges):
    m = len(edges)
    out = []
    for mult in itertools.product((0, 1, 2), repeat=m):
        deg = [0]*n
        for (u, v), k in zip(edges, mult):
            deg[u] += k; deg[v] += k
        if any(d % 2 or d == 0 for d in deg):
            continue
        # connectivity
        adj = {i: [] for i in range(n)}
        for (u, v), k in zip(edges, mult):
            if k: adj[u].append(v); adj[v].append(u)
        seen = {0}; st = [0]
        while st:
            a = st.pop()
            for b in adj[a]:
                if b not in seen: seen.add(b); st.append(b)
        if len(seen) == n:
            out.append(mult)
    return np.array(out, dtype=float)

def tight_sets(n, edges, x):
    res = []
    for mask in range(1, 2**(n-1)):          # sets not containing vertex n-1
        S = [i for i in range(n-1) if mask >> i & 1]
        ind = np.array([1.0 if ((u in S) != (v in S)) else 0.0 for (u, v) in edges])
        if abs(ind @ x - 2) < 1e-9:
            res.append((S, ind))
    S = [n-1]
    ind = np.array([1.0 if ((u in S) != (v in S)) else 0.0 for (u, v) in edges])
    res.append((S, ind))
    return res

def solve(F, rows, rhs_coeff):
    # min rho s.t. sum_F p_F * (row . F) - rho*rhs <= 0, sum p = 1
    N = len(F)
    A = np.array([np.append(F @ r, -h) for r, h in zip(rows, rhs_coeff)])
    c = np.zeros(N+1); c[-1] = 1
    Aeq = np.ones((1, N+1)); Aeq[0, -1] = 0
    r = linprog(c, A_ub=A, b_ub=np.zeros(len(A)), A_eq=Aeq, b_eq=[1], bounds=[(0, None)]*(N+1), method="highs")
    return r.fun

def report(name, n, edges, x):
    x = np.array(x, dtype=float)
    F = tours(n, edges)
    ts = tight_sets(n, edges, x)
    rhoT = solve(F, [ind for S, ind in ts], [2.0]*len(ts))
    sing = [(S, ind) for S, ind in ts if len(S) == 1] 
    # singletons: all n of them
    rows = []
    for v in range(n):
        rows.append(np.array([1.0 if v in e else 0.0 for e in edges]))
    rhoN = solve(F, rows, [2.0]*n)
    m = len(edges)
    rhoCV = solve(F, [np.eye(m)[i] for i in range(m)], list(x))
    print(f"{name}: n={n} m={m} tours={len(F)} tight sets={len(ts)}  rho_N={rhoN:.6f}  rho_T={rhoT:.6f}  rho_CV={rhoCV:.6f}")

def prism():
    e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]
    return 6, e, [.5]*6+[1]*3

def threepaths(k):
    # two triangles, i-th corners joined by a path with k internal vertices (all 1-edges)
    n = 6 + 3*k; e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5)]; x = [.5]*6
    nxt = 6
    for i in range(3):
        prev = i
        for _ in range(k):
            e.append((prev, nxt)); x.append(1); prev = nxt; nxt += 1
        e.append((prev, 3+i)); x.append(1)
    return n, e, x

def k5():
    e = list(itertools.combinations(range(5), 2)); return 5, e, [.5]*10

def k44minus():   # K_{4,4}-free: 4-regular circulant C8(1,2)? use C_7(1,2) x=1/2 : 4-regular, 4-edge-connected
    n = 7; e = sorted({tuple(sorted((i, (i+d) % n))) for i in range(n) for d in (1, 2)}); return n, e, [.5]*len(e)

def petersen_half():
    # Petersen with x = 2/3 everywhere is in subtour polytope (3-regular, 3-edge-connected: cuts >= 3*2/3 = 2)
    outer = [(i, (i+1) % 5) for i in range(5)]; inner = [(5+i, 5+(i+2) % 5) for i in range(5)]; sp = [(i, 5+i) for i in range(5)]
    e = outer+inner+sp; return 10, e, [2/3]*15

if __name__ == "__main__":
    report("prism", *prism())
    report("K5 half", *k5())
    report("C7(1,2) half", *k44minus())
    report("3paths k=1", *threepaths(1))
    if len(sys.argv) > 1:
        report("Petersen 2/3", *petersen_half())
