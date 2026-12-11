"""CRAFTSMAN T005: exact 'ratio machine' for small subtour-LP points x.

For a point x of the subtour polytope (given on its support graph) computes, by Kelley cutting planes
over the cone C(x) = { c = sum_{S tight} w_S * delta(S) on supp(x), w >= 0 } (shortest-path closure on supp(x)):
  gap(x)   = max_{c in C(x)} OPT(c) / c.x          (exact integrality gap AT x; pricing = brute-force TSP)
  rhoME(x) = max_{c in C(x)} E_T[c(T)+minjoin_c(T)] / c.x, T ~ max-entropy tree with marginals (1-1/n)x
Both are maxima of a concave function of w over a simplex (2*sum w = 1), so Kelley's method is exact up to tol.
Also prints, per tight set S, P[|T cap delta(S)| even] under max entropy and E|F cap delta(S)|/2 at the optimum.
"""
import itertools, sys, math
import numpy as np
from scipy.optimize import linprog

def spanning_trees(n, edges):
    m = len(edges); out = []
    for comb in itertools.combinations(range(m), n-1):
        p = list(range(n))
        def f(a):
            while p[a] != a:
                p[a] = p[p[a]]; a = p[a]
            return a
        ok = True
        for i in comb:
            a, b = f(edges[i][0]), f(edges[i][1])
            if a == b: ok = False; break
            p[a] = b
        if ok: out.append(comb)
    return out

def max_entropy(n, edges, x, trees, tol=1e-12):
    m = len(edges); z = (1-1/n)*np.array(x)
    M = np.zeros((len(trees), m))
    for i, t in enumerate(trees): M[i, list(t)] = 1
    g = np.zeros(m)
    for it in range(200000):
        lw = M @ g; lw -= lw.max(); p = np.exp(lw); p /= p.sum()
        marg = p @ M
        err = np.abs(marg - z).max()
        if err < tol: break
        g += 0.5*(np.log(z) - np.log(marg))
    return p, M, err

def tight_sets(n, edges, x):
    res = []
    for r in range(1, n):
        for S in itertools.combinations(range(1, n), r):
            Ss = set(S)
            val = sum(xe for (u, v), xe in zip(edges, x) if (u in Ss) != (v in Ss))
            if abs(val-2) < 1e-9: res.append(Ss)
    return res

class Inst:
    def __init__(self, name, n, wedges):
        self.name = name; self.n = n
        self.edges = [(u, v) for u, v, _ in wedges]; self.x = [xe for _, _, xe in wedges]
        self.m = len(self.edges)
        deg = np.zeros(n)
        for (u, v), xe in zip(self.edges, self.x): deg[u] += xe; deg[v] += xe
        assert np.allclose(deg, 2), deg
        # subtour feasibility
        for r in range(1, n):
            for S in itertools.combinations(range(1, n), r):
                Ss = set(S)
                assert sum(xe for (u, v), xe in zip(self.edges, self.x) if (u in Ss) != (v in Ss)) > 2-1e-9, S
        self.tight = tight_sets(n, self.edges, self.x)
        self.A = np.array([[1.0 if ((u in S) != (v in S)) else 0.0 for (u, v) in self.edges] for S in self.tight])  # S x e
        self.trees = spanning_trees(n, self.edges)
        self.p, self.M, err = max_entropy(n, self.edges, self.x, self.trees)
        assert err < 1e-9, err
        # group trees by odd set
        self.byO = {}
        for i, t in enumerate(self.trees):
            d = [0]*n
            for e in t: d[self.edges[e][0]] += 1; d[self.edges[e][1]] += 1
            O = tuple(v for v in range(n) if d[v] % 2)
            self.byO[O] = self.byO.get(O, 0) + self.p[i]
        self.ET = self.p @ self.M  # expected tree edge vector

    def sp(self, c):
        n = self.n; D = np.full((n, n), np.inf); nxt = [[None]*n for _ in range(n)]
        for i in range(n): D[i, i] = 0
        for k, (u, v) in enumerate(self.edges):
            if c[k] < D[u, v]:
                D[u, v] = D[v, u] = c[k]; nxt[u][v] = (v, k); nxt[v][u] = (u, k)
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if D[i, k]+D[k, j] < D[i, j]-1e-15:
                        D[i, j] = D[i, k]+D[k, j]; nxt[i][j] = nxt[i][k]
        return D, nxt

    def pathvec(self, nxt, u, v):
        vec = np.zeros(self.m)
        while u != v:
            u2, k = nxt[u][v]; vec[k] += 1; u = u2
        return vec

    def minjoin(self, D, nxt, O):
        O = list(O)
        if not O: return 0.0, np.zeros(self.m)
        best = [math.inf, None]
        def rec(rem, cost, pairs):
            if cost >= best[0]: return
            if not rem:
                best[0] = cost; best[1] = list(pairs); return
            a = rem[0]
            for i in range(1, len(rem)):
                b = rem[i]
                rec(rem[1:i]+rem[i+1:], cost+D[a, b], pairs+[(a, b)])
        rec(O, 0.0, [])
        vec = sum(self.pathvec(nxt, a, b) for a, b in best[1])
        return best[0], vec

    def f_ME(self, w):
        c = w @ self.A; D, nxt = self.sp(c)
        vec = self.ET.copy(); val = c @ self.ET
        for O, pr in self.byO.items():
            cost, jv = self.minjoin(D, nxt, O); val += pr*cost; vec += pr*jv
        return val, vec

    def f_OPT(self, w):
        c = w @ self.A; D, nxt = self.sp(c); n = self.n
        perms = np.array(list(itertools.permutations(range(1, n))))
        full = np.hstack([np.zeros((len(perms), 1), int), perms, np.zeros((len(perms), 1), int)])
        costs = D[full[:, :-1], full[:, 1:]].sum(1)
        i = costs.argmin(); tour = full[i]
        vec = sum(self.pathvec(nxt, tour[j], tour[j+1]) for j in range(n))
        return costs[i], vec

    def kelley(self, f, tol=1e-7, maxit=400):
        k = len(self.tight); w = np.full(k, 0.5/k); cuts = []; best = -1; bestw = w; bestvec = None
        for it in range(maxit):
            val, vec = f(w)
            if val > best: best, bestw, bestvec = val, w.copy(), vec
            cuts.append(self.A @ vec)  # t <= cuts . w
            # max t : t - g.w <= 0, 2 sum w = 1, w>=0
            cobj = np.zeros(k+1); cobj[-1] = -1
            Aub = np.hstack([-np.array(cuts), np.ones((len(cuts), 1))]); bub = np.zeros(len(cuts))
            Aeq = np.hstack([2*np.ones((1, k)), np.zeros((1, 1))])
            r = linprog(cobj, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=[1], bounds=[(0, None)]*k+[(None, None)], method='highs')
            ub = -r.fun; w = r.x[:k]
            if ub - best < tol: break
        return best, ub, bestw, bestvec, it+1

    def report(self):
        print(f"== {self.name}: n={self.n}, m={self.m}, trees={len(self.trees)}, tight sets={len(self.tight)}, odd-set classes={len(self.byO)}")
        gap, gub, gw, gvec, git = self.kelley(self.f_OPT)
        me, mub, mw, mvec, mit = self.kelley(self.f_ME)
        print(f"   gap(x)   = {gap:.6f}  (Kelley ub {gub:.6f}, {git} its)")
        print(f"   rhoME(x) = {me:.6f}  (Kelley ub {mub:.6f}, {mit} its)")
        # per tight set: parity under ME, crossings at the ME-worst cost
        peven = []
        for S in self.tight:
            cr = self.M @ np.array([1.0 if ((u in S) != (v in S)) else 0.0 for (u, v) in self.edges])
            peven.append(float(self.p @ (cr % 2 == 0)))
        cross = self.A @ mvec
        act = [(sorted(S), round(mw[i]*2, 4), round(peven[i], 4), round(cross[i]/2, 4)) for i, S in enumerate(self.tight) if mw[i] > 1e-6]
        print("   worst ME dual (S, 2w_S, P[S even], E|F cap dS|/2):")
        for a in act: print("     ", a)
        print(f"   min/max P[S even] over all tight S: {min(peven):.4f} / {max(peven):.4f}")
        return gap, me

def K5():
    return Inst("K5 all-1/2", 5, [(u, v, .5) for u, v in itertools.combinations(range(5), 2)])
def octa():
    return Inst("octahedron all-1/2", 6, [(u, v, .5) for u, v in itertools.combinations(range(6), 2) if (u % 3) != (v % 3)])
def K44():
    return Inst("K4,4 all-1/2", 8, [(u, 4+v, .5) for u in range(4) for v in range(4)])
def circ(n):
    return Inst(f"C{n}^2 all-1/2", n, [(i, (i+1) % n, .5) for i in range(n)]+[(i, (i+2) % n, .5) for i in range(n)])
def envelope(k):
    # two half-triangles joined by three paths of k vertices each (1-edges)
    n = 3*k; E = []
    idx = lambda i, j: i*k+j
    for i in range(3):
        for j in range(k-1): E.append((idx(i, j), idx(i, j+1), 1.0))
    for a, b in ((0, 1), (1, 2), (0, 2)):
        E.append((idx(a, 0), idx(b, 0), .5)); E.append((idx(a, k-1), idx(b, k-1), .5))
    return Inst(f"envelope k={k}", n, E)
def ring(mm):
    # mm one-edges (u_i,v_i); half edges u_i u_{i+1}, v_i v_{i+1}  (a 'donut-like' ring; NOT checked against JKW's k-donut)
    E = []
    for i in range(mm):
        E.append((2*i, 2*i+1, 1.0)); j = (i+1) % mm
        E.append((2*i, 2*j, .5)); E.append((2*i+1, 2*j+1, .5))
    return Inst(f"ring of {mm} one-edges", 2*mm, E)

def squares(k):
    # k half-squares (u_i,u_{i+1},v_{i+1},v_i), i even, joined in a ring by one-edges u_iu_{i+1}, v_iv_{i+1}, i odd
    # (the JKW k-donut of arXiv 2311.01950 without its two special vertices w0,w1)
    N = 2*k; E = []
    u = lambda i: 2*(i % N); v = lambda i: 2*(i % N)+1
    for i in range(N):
        E.append((u(i), v(i), .5))
        xe = .5 if i % 2 == 0 else 1.0
        E.append((u(i), u(i+1), xe)); E.append((v(i), v(i+1), xe))
    return Inst(f"ring of {k} half-squares", 2*N, E)

if __name__ == "__main__":
    which = sys.argv[1:] or ["K5", "octa", "env2", "env3", "C7", "C8", "K44", "ring3", "ring4"]
    table = {"K5": K5, "octa": octa, "K44": K44, "C7": lambda: circ(7), "C8": lambda: circ(8), "C9": lambda: circ(9),
             "env2": lambda: envelope(2), "env3": lambda: envelope(3), "env4": lambda: envelope(4),
             "sq2": lambda: squares(2), "ring3": lambda: ring(3), "ring4": lambda: ring(4), "ring5": lambda: ring(5)}
    for nm in which:
        table[nm]().report(); sys.stdout.flush()
