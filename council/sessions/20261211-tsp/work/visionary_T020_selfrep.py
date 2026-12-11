"""VISIONARY T020. Three float-LP experiments (HiGHS; exact enumeration of all connected Eulerian spanning
multigraphs with multiplicities 0,1,2 in supp(x); no certificates).
 (1) R1 with doubling: tours with F[S] connected for every tight set S avoiding a root r  (hierarchical tours).
     rho_CV^{R1}, rho_T^{R1} on envelopes, vs unrestricted.   Question: is the 'cover + transit' (no split) interface
     capped at 3/2 also when doubling is allowed?
 (2) R_E(rho): refund d ANYWHERE (0<=d<=x, d(E)=mu), not at one vertex: is rho(x-d) in Q ?  sampled extreme d.
 (3) root pair law at a 4-edge root, spread datum d=(mu/2)x (root marginals exactly x): range of the mass kappa_M of each
     pairing M and whether the uniform (max-entropy) pair law is accepted.
"""
import itertools, sys, random
import numpy as np
from scipy.optimize import linprog
from visionary_T015_bridge_lp import tours, cut_rows, solve

def envelope(a):
    """E(a0,a1,a2): triangles alpha_i=i, beta_i=3+i (half edges), path i has a_i inner vertices (1-edges)."""
    edges = [(0,1),(0,2),(1,2),(3,4),(3,5),(4,5)]; x = [0.5]*6; n = 6; paths = []
    for i in range(3):
        prev = i; inner = []
        for _ in range(a[i]):
            edges.append((prev, n)); x.append(1.0); inner.append(n); prev = n; n += 1
        edges.append((prev, 3+i)); x.append(1.0); paths.append(inner)
    return n, edges, np.array(x), paths

def conn_inside(mult, edges, S):
    S = set(S); adj = {v: [] for v in S}
    for (u, v), k in zip(edges, mult):
        if k and u in S and v in S: adj[u].append(v); adj[v].append(u)
    s0 = next(iter(S)); seen = {s0}; st = [s0]
    while st:
        a = st.pop()
        for b in adj[a]:
            if b not in seen: seen.add(b); st.append(b)
    return len(seen) == len(S)

def tight_sets(n, edges, x, avoid):
    out = []
    for mask in range(1, 2**n - 1):
        if (mask >> avoid) & 1: continue
        S = [v for v in range(n) if (mask >> v) & 1]
        if len(S) < 2: continue
        val = sum(xe for (u, v), xe in zip(edges, x) if ((mask >> u) & 1) != ((mask >> v) & 1))
        if abs(val - 2) < 1e-9: out.append(S)
    return out

def exp1(a):
    n, edges, x, paths = envelope(a); m = len(edges)
    F = tours(n, edges); C = cut_rows(n, edges); cv = C @ x; tight = C[np.abs(cv-2) < 1e-9]; I = np.eye(m)
    base_cv = solve(F, I, x); base_t = solve(F, tight, [2.0]*len(tight))
    print(f"E{a}: n={n} tours={len(F)} unrestricted rho_CV={base_cv:.5f} rho_T={base_t:.5f}", flush=True)
    for r in sorted(set([0, 3] + [p[0] for p in paths if p] )):
        TS = tight_sets(n, edges, x, r)
        keep = np.array([all(conn_inside(f, edges, S) for S in TS) for f in F])
        F1 = F[keep]
        r_cv = solve(F1, I, x); r_t = solve(F1, tight, [2.0]*len(tight))
        print(f"   root r={r}: {len(TS)} tight sets avoiding r, hierarchical tours {len(F1)}: rho_CV^R1={r_cv:.5f} rho_T^R1={r_t:.5f}", flush=True)
    # Craftsman's bad chain family (needs a0>=2): r = first inner vertex of P0, r' = second
    if a[0] >= 2:
        r, r2 = paths[0][0], paths[0][1]
        V = set(range(n)); S1 = V - {r, r2}; S2 = S1 - {0}
        P1 = {1, 4} | set(paths[1]); P2 = {2, 5} | set(paths[2]); S3 = P1 | P2
        fam = [S1, S2, S3, P1, P2]
        keep = np.array([all(conn_inside(f, edges, S) for S in fam) for f in F]); F1 = F[keep]
        print(f"   Craftsman chain family only (5 sets): rho_CV^R1={solve(F1, I, x):.5f} rho_T^R1={solve(F1, tight, [2.0]*len(tight)):.5f}", flush=True)

def exp2(name, n, edges, x, mu, rho, nsamp=400, seed=1):
    x = np.array(x, float); m = len(edges); F = tours(n, edges); I = np.eye(m); rnd = random.Random(seed)
    worst = 0; arg = None; cnt = 0
    for _ in range(nsamp):
        order = list(range(m)); rnd.shuffle(order); d = np.zeros(m); rest = mu
        for i in order:
            t = min(x[i], rest); d[i] = t; rest -= t
            if rest <= 1e-12: break
        v = solve(F, I, x - d); cnt += 1
        if v > worst: worst, arg = v, d.copy()
    print(f"R_E  {name}: mu={mu:.4f} target rho={rho:.5f}: worst t* over {cnt} random extreme d anywhere = {worst:.5f}"
          + ("" if worst <= rho + 1e-7 else f"   VIOLATION d={dict((edges[i], round(arg[i],4)) for i in range(m) if arg[i]>0)}"), flush=True)

def exp3(name, n, edges, x, u, rho):
    """root u with 4 support edges, root marginals exactly x (d=(mu/2)x), usage <= rho x elsewhere, degree 2 at u."""
    x = np.array(x, float); m = len(edges); F = tours(n, edges)
    idx = [i for i, e in enumerate(edges) if u in e]
    if len(idx) != 4: return
    Fu = F[F[:, idx].sum(axis=1) == 2]
    N = len(Fu); other = [i for i in range(m) if i not in idx]
    A_ub = Fu[:, other].T; b_ub = rho * x[other]
    A_eq = [np.ones(N)] + [Fu[:, i] for i in idx]; b_eq = [1.0] + [x[i] for i in idx]
    pairings = [((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))]
    def pairmass(p):
        a, b = idx[p[0]], idx[p[1]]
        return ((Fu[:, a] == 1) & (Fu[:, b] == 1)).astype(float)
    res = []
    for M in pairings:
        w = pairmass(M[0]) + pairmass(M[1])
        lo = linprog(w, A_ub=A_ub, b_ub=b_ub, A_eq=np.array(A_eq), b_eq=b_eq, bounds=[(0, None)]*N, method="highs")
        hi = linprog(-w, A_ub=A_ub, b_ub=b_ub, A_eq=np.array(A_eq), b_eq=b_eq, bounds=[(0, None)]*N, method="highs")
        res.append((lo.fun if lo.status == 0 else None, -hi.fun if hi.status == 0 else None))
    # uniform pair law: each of 6 pairs prob 1/6 (requires x=1/2 on the 4 root edges)
    Aeq2 = [np.ones(N)] + [pairmass(p) for p in itertools.combinations(range(4), 2)]
    un = linprog(np.zeros(N), A_ub=A_ub, b_ub=b_ub, A_eq=np.array(Aeq2), b_eq=[1.0] + [1/6]*6, bounds=[(0, None)]*N, method="highs")
    names = [f"{edges[idx[M[0][0]]]}{edges[idx[M[0][1]]]}|{edges[idx[M[1][0]]]}{edges[idx[M[1][1]]]}" for M in pairings]
    print(f"pairlaw {name} root {u} rho={rho:.4f}: " + "; ".join(f"kappa[{nm}] in [{lo:.4f},{hi:.4f}]" if lo is not None else f"kappa[{nm}] infeasible" for nm, (lo, hi) in zip(names, res))
          + f" | uniform pair law accepted: {un.status == 0}", flush=True)

if __name__ == "__main__":
    which = sys.argv[1]
    if which == "r1":
        for a in [(1,1,1), (2,1,1), (2,1,2)]: exp1(a)
    if which == "re":
        n, edges, x, _ = envelope((0,0,0)); 
        for mu, rho in [(0.5, 4/3), (2/3, 1.5), (98/149, 1.49)]: exp2("prism", n, edges, x, mu, rho)
        n, edges, x, _ = envelope((1,1,1))
        for mu, rho in [(0.5, 4/3), (2/3, 1.5), (98/149, 1.49)]: exp2("E(1,1,1)", n, edges, x, mu, rho, nsamp=250)
        # K5/2
        e5 = list(itertools.combinations(range(5), 2))
        for mu, rho in [(0.5, 4/3), (2/3, 1.5), (98/149, 1.49)]: exp2("K5/2", 5, e5, [0.5]*10, mu, rho)
        # K33 at 2/3 (third-integral point, not a vertex)
        e33 = [(i, 3+j) for i in range(3) for j in range(3)]
        for mu, rho in [(0.5, 4/3), (2/3, 1.5)]: exp2("K33@2/3", 6, e33, [2/3]*9, mu, rho)
    if which == "pair":
        e5 = list(itertools.combinations(range(5), 2))
        for rho in (4/3, 1.4, 1.49, 1.5): exp3("K5/2", 5, e5, [0.5]*10, 0, rho)
        # chain core: K5/2 with vertex 4 replaced by a doubled path w0=w1=w2 (5,6,7): half-edge model: doubled edge = 1-edge
        # here: envelope-like instance with a 4-edge root on a doubled chain is not half-integral-simple; use octahedron/2 instead
        octa = [(a, b) for a, b in itertools.combinations(range(6), 2) if (a, b) not in [(0,5),(1,4),(2,3)]]
        for rho in (4/3, 1.4, 1.5): exp3("octa/2", 6, octa, [0.5]*12, 0, rho)
