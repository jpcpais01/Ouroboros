"""CRAFTSMAN T027: the INTUITIONIST's Conjecture PB (T023) as LPs.  FLOAT HiGHS (tolerance 1e-7), exact enumerations.

Setting: x subtour point, root u, d on delta(u) with d(delta(u)) = 2/3, z0 = x on E(V-u).  A tour with deg(u) = 2 is
F = T + {us,ut} + J (Lemma P of T023): T spanning tree of V-u, J a join for odd(T) xor {s} xor {t} inside V-u.
S (subset of V-u) is ODD for (T,s,t) iff |delta_T(S)| + [S separates s,t] is odd.
 FIRST  (first half of PB): law on (T,s,t), E chi^T = z0 exactly, endpoint marginals = 3/2 (x-d),
        Pr[S odd] <= 1/2 z0(delta(S)) + tau for all S;  report min tau  (PB first half <=> tau <= 0).
 Z0     law on (T,s,t,J) with E chi^T = z0, endpoints <= rho (x-d), E chi^J <= (rho-1) z0;  min rho.  (joins through the
        Edmonds-Johnson description: w(delta(S)) >= p for every odd S, homogenised.)   Z0 = 3/2 <=> "tree marginals free".
 FREE   the same without the marginal equality, rows E[chi^T + chi^J] <= rho z0: this is R itself (sanity: 3/2).
 JOIN   for a GIVEN law on (T,s,t): do joins with mean <= 1/2 z0 exist?  (second half of PB for that law.)
 FIXED  for a GIVEN tree law (K5/2 question): min rho over endpoints and joins.
Usage: python3 craftsman_T027_pb.py small | k5 | chp FILE n [count]
"""
import sys, os, itertools, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix
from craftsman_T016_rroot import extreme_d, envelope_point, read_chp


class Rooted:
    def __init__(self, n, edges, x, u):
        self.n, self.edges, self.x, self.u = n, edges, x, u
        self.V = [v for v in range(n) if v != u]
        self.E0 = [k for k, e in enumerate(edges) if u not in e]            # edges of V-u
        self.Eu = [k for k, e in enumerate(edges) if u in e]
        self.nb = [edges[k][0] + edges[k][1] - u for k in self.Eu]
        self.trees = []
        for comb in itertools.combinations(range(len(self.E0)), n - 2):
            par = {v: v for v in self.V}

            def find(a):
                while par[a] != a:
                    par[a] = par[par[a]]; a = par[a]
                return a
            ok = True
            for i in comb:
                a, b = edges[self.E0[i]]; ra, rb = find(a), find(b)
                if ra == rb:
                    ok = False; break
                par[ra] = rb
            if ok:
                self.trees.append(comb)
        v0 = self.V[0]
        self.cuts = [S for r in range(1, n - 1) for S in map(frozenset, itertools.combinations(self.V, r)) if v0 not in S]
        self.cutE = [[i for i, k in enumerate(self.E0) if (edges[k][0] in S) != (edges[k][1] in S)] for S in self.cuts]
        self.tpar = np.array([[len(set(ce) & set(T)) % 2 for ce in self.cutE] for T in self.trees], dtype=np.int8)
        self.pairs = [(a, b) for a in range(len(self.nb)) for b in range(a, len(self.nb))]
        self.sep = np.array([[int((self.nb[a] in S) != (self.nb[b] in S)) for S in self.cuts] for (a, b) in self.pairs], dtype=np.int8)

    def triples(self, z, treeidx=None):
        """(tree index, pair index) with usable endpoints"""
        live = [i for i, (a, b) in enumerate(self.pairs) if z[self.Eu[a]] > 0 and z[self.Eu[b]] > 0]
        return [(t, p) for t in (range(len(self.trees)) if treeidx is None else treeidx) for p in live]

    def first(self, d):
        z = list(self.x)
        for k, dk in zip(self.Eu, d):
            z[k] -= dk
        tr = self.triples(z); nv = len(tr) + 1
        c = np.zeros(nv); c[-1] = 1
        Aeq = lil_matrix((1 + len(self.E0) + len(self.Eu), nv)); beq = []
        for j, (t, p) in enumerate(tr):
            Aeq[0, j] = 1
            for i in self.trees[t]:
                Aeq[1 + i, j] = 1
            a, b = self.pairs[p]
            Aeq[1 + len(self.E0) + a, j] += 1; Aeq[1 + len(self.E0) + b, j] += 1
        beq = [1.0] + [float(self.x[k]) for k in self.E0] + [1.5 * float(z[k]) for k in self.Eu]
        Aub = lil_matrix((len(self.cuts), nv)); bub = []
        odd = np.array([(self.tpar[t] + self.sep[p]) % 2 for (t, p) in tr], dtype=float).T        # cuts x triples
        Aub[:, :len(tr)] = odd; Aub[:, -1] = -1
        bub = [0.5 * sum(float(self.x[self.E0[i]]) for i in ce) for ce in self.cutE]
        res = linprog(c, A_ub=csr_matrix(Aub), b_ub=bub, A_eq=csr_matrix(Aeq), b_eq=beq, bounds=[(0, None)] * len(tr) + [(None, None)], method='highs')
        if res.status != 0:
            return None, None, tr
        return res.fun, res.x[:len(tr)], tr

    def joinlp(self, d, mode, fixed=None, law=None):
        """mode 'Z0' | 'FREE' | 'FIXED' (fixed = {tree index: prob}) | 'JOIN' (law = {(t,p): prob}).  returns min rho
        (for JOIN: min sigma with E chi^J <= sigma z0; second half holds iff sigma <= 1/2)."""
        z = list(self.x)
        for k, dk in zip(self.Eu, d):
            z[k] -= dk
        if mode == 'JOIN':
            tr = sorted(law)
        else:
            tr = self.triples(z, None if fixed is None else sorted(fixed))
        K = len(tr); m0 = len(self.E0); nv = K * (1 + m0) + 1          # p_j, w_j (m0 each), rho
        oddm = np.array([(self.tpar[t] + self.sep[p]) % 2 for (t, p) in tr], dtype=np.int8)       # triples x cuts
        rows = []; cols = []; vals = []; bub = []; r = 0
        # join cuts: p_j - w_j(delta S) <= 0 for odd S
        for j in range(K):
            for s in np.nonzero(oddm[j])[0]:
                rows.append(r); cols.append(j); vals.append(1.0)
                for i in self.cutE[s]:
                    rows.append(r); cols.append(K + j * m0 + i); vals.append(-1.0)
                bub.append(0.0); r += 1
        # edge rows
        for i in range(m0):
            xe = float(self.x[self.E0[i]])
            for j, (t, p) in enumerate(tr):
                rows.append(r); cols.append(K + j * m0 + i); vals.append(1.0)
                if mode in ('FREE', 'FIXED') and i in self.trees[t]:
                    rows.append(r); cols.append(j); vals.append(1.0)
            rows.append(r); cols.append(nv - 1); vals.append(-xe)
            bub.append(xe if mode == 'Z0' else 0.0)                 # Z0: E chi^J <= (rho - 1) z0
            if mode == 'Z0':
                bub[-1] = -xe
            r += 1
        if mode != 'JOIN':
            for a, k in enumerate(self.Eu):
                if z[k] == 0:
                    continue
                for j, (t, p) in enumerate(tr):
                    cnt = (self.pairs[p][0] == a) + (self.pairs[p][1] == a)
                    if cnt:
                        rows.append(r); cols.append(j); vals.append(float(cnt))
                rows.append(r); cols.append(nv - 1); vals.append(-float(z[k])); bub.append(0.0); r += 1
        er = []; ec = []; ev = []; beq = []; q = 0
        if mode == 'JOIN':
            for j, key in enumerate(tr):
                er.append(q); ec.append(j); ev.append(1.0); beq.append(law[key]); q += 1
        else:
            for j in range(K):
                er.append(q); ec.append(j); ev.append(1.0)
            beq.append(1.0); q += 1
            if mode == 'Z0':
                for i in range(m0):
                    for j, (t, p) in enumerate(tr):
                        if i in self.trees[t]:
                            er.append(q); ec.append(j); ev.append(1.0)
                    beq.append(float(self.x[self.E0[i]])); q += 1
            if mode == 'FIXED':
                for t in sorted(fixed):
                    for j, (tt, p) in enumerate(tr):
                        if tt == t:
                            er.append(q); ec.append(j); ev.append(1.0)
                    beq.append(fixed[t]); q += 1
        c = np.zeros(nv); c[-1] = 1
        res = linprog(c, A_ub=csr_matrix((vals, (rows, cols)), shape=(r, nv)), b_ub=bub,
                      A_eq=csr_matrix((ev, (er, ec)), shape=(q, nv)), b_eq=beq, bounds=[(0, None)] * nv, method='highs')
        return res.fun if res.status == 0 else None


def nonspread(R, mu=Fr(2, 3)):
    out = []
    for d in extreme_d([R.x[k] for k in R.Eu], mu):
        out.append(d)
    return out


def run(name, n, edges, x, rng, nlaws=4, doZ0=True, roots=None):
    t0 = time.time(); tot = 0; f_ok = 0; z_ok = 0; fr_ok = 0; jl = 0; jl_ok = 0; worst_tau = -9; worstZ = 0; fails = []
    for u in (range(n) if roots is None else roots):
        R = Rooted(n, edges, x, u)
        for d in nonspread(R):
            tot += 1
            tau, lam, tr = R.first(d)
            if tau is None:
                fails.append((u, [str(t) for t in d], 'first half infeasible')); continue
            worst_tau = max(worst_tau, tau); f_ok += tau <= 1e-7
            if tau > 1e-7:
                fails.append((u, [str(t) for t in d], f'tau={tau:.6f}'))
            if doZ0:
                v = R.joinlp(d, 'Z0'); z_ok += (v is not None and v <= 1.5 + 1e-7); worstZ = max(worstZ, v if v is not None else 9)
                if v is None or v > 1.5 + 1e-7:
                    fails.append((u, [str(t) for t in d], f'Z0={v}'))
            # second half on vertex laws of the first-half polytope (tau = 0): random objectives
            if tau <= 1e-7 and nlaws:
                z = list(R.x)
                for k, dk in zip(R.Eu, d):
                    z[k] -= dk
                for _ in range(nlaws):
                    law = first_vertex(R, d, rng)
                    if law is None:
                        continue
                    s = R.joinlp(d, 'JOIN', law=law); jl += 1; jl_ok += (s is not None and s <= 0.5 + 1e-7)
                    if s is None or s > 0.5 + 1e-7:
                        fails.append((u, [str(t) for t in d], f'a first-half law needs joins of mean {s:.5f} z0 > 1/2',
                                      [(round(pr, 6), [R.edges[R.E0[i]] for i in R.trees[t]], (R.nb[R.pairs[p][0]], R.nb[R.pairs[p][1]])) for (t, p), pr in sorted(law.items())]))
    print(f"{name}: {tot} (u, extreme d) pairs at mass 2/3: first half holds {f_ok}/{tot} (max tau {worst_tau:.2e}); "
          + (f"Z0 = 3/2 in {z_ok}/{tot} (max {worstZ:.6f}); " if doZ0 else "")
          + f"second half on random vertex laws of the first-half polytope: {jl_ok}/{jl} [{time.time()-t0:.0f}s]", flush=True)
    for f in fails[:6]:
        print("      ", f, flush=True)
    return fails


def first_vertex(R, d, rng):
    """a vertex of the first-half polytope (tau = 0) for a random linear objective"""
    z = list(R.x)
    for k, dk in zip(R.Eu, d):
        z[k] -= dk
    tr = R.triples(z); nv = len(tr)
    Aeq = lil_matrix((1 + len(R.E0) + len(R.Eu), nv))
    for j, (t, p) in enumerate(tr):
        Aeq[0, j] = 1
        for i in R.trees[t]:
            Aeq[1 + i, j] = 1
        a, b = R.pairs[p]
        Aeq[1 + len(R.E0) + a, j] += 1; Aeq[1 + len(R.E0) + b, j] += 1
    beq = [1.0] + [float(R.x[k]) for k in R.E0] + [1.5 * float(z[k]) for k in R.Eu]
    odd = np.array([(R.tpar[t] + R.sep[p]) % 2 for (t, p) in tr], dtype=float).T
    bub = [0.5 * sum(float(R.x[R.E0[i]]) for i in ce) + 1e-9 for ce in R.cutE]
    c = np.array([rng.random() for _ in range(nv)])
    res = linprog(c, A_ub=odd, b_ub=bub, A_eq=csr_matrix(Aeq), b_eq=beq, bounds=[(0, None)] * nv, method='highs-ds')
    if res.status != 0:
        return None
    return {tr[j]: float(v) for j, v in enumerate(res.x) if v > 1e-9}


if __name__ == '__main__':
    mode = sys.argv[1]; rng = random.Random(27)
    if mode == 'small':
        run("K4", 4, list(itertools.combinations(range(4), 2)), [Fr(2, 3)] * 6, rng, roots=[0])
        run("K5/2", 5, list(itertools.combinations(range(5), 2)), [Fr(1, 2)] * 10, rng, roots=[0])
        e = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
        run("prism", 6, e, [Fr(1, 2)] * 6 + [Fr(1)] * 3, rng, roots=[0])
        for abc in ((0, 0, 1), (1, 1, 1), (0, 0, 2), (2, 2, 2)):
            n, e, x = envelope_point(*abc); run(f"E{abc} n={n}", n, e, x, rng, doZ0=(n <= 9))
    elif mode == 'chp':
        path, n = sys.argv[2], int(sys.argv[3]); count = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
        doZ0 = len(sys.argv) > 5
        nf = 0
        for i, (edges, x) in enumerate(read_chp(path, n)[:count]):
            nf += bool(run(f"CHP n={n} #{i} denoms={sorted(set(v.denominator for v in x))}", n, edges, x, rng, nlaws=2, doZ0=doZ0))
        print(f"# n={n}: instances with at least one failure line: {nf}")
    elif mode == 'k5':
        # which tree laws of K4 = K5/2 - u with marginals 1/2 fail?  vertices of {laws on the 16 trees, marginals 1/2}
        n = 5; edges = list(itertools.combinations(range(5), 2)); x = [Fr(1, 2)] * 10; R = Rooted(n, edges, x, 0)
        d = (Fr(1, 2), Fr(1, 6), Fr(0), Fr(0))          # edge (0,1) removed entirely: forbidden end v = 1; (0,2) partial
        T = R.trees; m0 = len(R.E0)
        deg = [[sum(1 for i in t if v in edges[R.E0[i]]) for v in range(5)] for t in T]
        Aeq = np.zeros((1 + m0, len(T))); Aeq[0] = 1
        for j, t in enumerate(T):
            for i in t:
                Aeq[1 + i, j] = 1
        seen = {}
        for _ in range(400):
            c = np.array([rng.random() for _ in T])
            res = linprog(c, A_eq=Aeq, b_eq=[1.0] + [0.5] * m0, bounds=[(0, None)] * len(T), method='highs-ds')
            key = tuple(sorted((j, round(float(v), 6)) for j, v in enumerate(res.x) if v > 1e-9))
            if key in seen:
                continue
            fixed = {j: float(v) / float(sum(res.x[res.x > 1e-9])) for j, v in enumerate(res.x) if v > 1e-9}
            rho = R.joinlp(d, 'FIXED', fixed=fixed)
            # first half restricted to this tree law
            p3 = sum(pr for j, pr in key if deg[j][1] == 3); p1 = sum(pr for j, pr in key if deg[j][1] == 1)
            p3w = sum(pr for j, pr in key if deg[j][2] == 3)
            seen[key] = (rho, len(key), p3, p1, p3w)
        from collections import Counter
        C = Counter((round(v[0], 5), v[1], round(v[2], 4), round(v[3], 4), round(v[4], 4)) for v in seen.values())
        print(f"K5/2, root 0, d = 1/2 on (0,1) + 1/6 on (0,2): {len(seen)} distinct vertex tree laws (marginals 1/2 on K4)")
        print("  (min rho with this tree law, #trees, Pr[deg_T(v)=3] at the forbidden end v=1, Pr[deg_T(v)=1], Pr[deg_T(w)=3] at the partial end w=2): count")
        for k, v in sorted(C.items()):
            print("    ", k, v)
