"""CRAFTSMAN T027: exact test of the VISIONARY's HT-R (T021): hierarchical tours.

A tour F (connected Eulerian spanning multigraph of supp(x), multiplicities 0,1,2) is HIERARCHICAL w.r.t. the root u if
F[S] is connected for every x-tight set S (x(delta(S)) = 2, |S| >= 2) that does not contain u  (S = V-u included).
HT-R(rho) at (x,u,d):  rho (x-d) dominates a convex combination of tours hierarchical w.r.t. u,
                       d on delta(u), 0 <= d <= x, d(delta(u)) = mu = 2 - 2/rho.
Method: ALL tours with multiplicities <= 2 are enumerated (cycle space x doubled sets, vectorised connectivity),
filtered per root; LP by column generation with exact pricing over the enumerated list.
Certificates (Fractions):
  UPPER  rational law lam on hierarchical tours with sum_F lam_F F_e <= rho0 (x-d)_e on every edge  (rho0 = 2/(2-mu));
         with the root cut this proves t*_H = rho0, i.e. HT-R holds at (x,u,d).
  LOWER  integer cost c with  min over ALL enumerated hierarchical tours of c(F) > rho0 * c.(x-d)   (exact refutation,
         relative to the completeness of the enumeration).
hier=False gives plain R with the same code (no filter): used to compare critical masses.
Upper certificates are written to disk (one JSON line per (instance,u,d,mu)); verify with craftsman_T027_htr_verify.py.
Usage: python3 craftsman_T027_htr.py named | strict12 | chp FILE n [first count] | value FILE n | masses FILE n
"""
import sys, os, time, itertools, json, gzip
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from math import gcd
import numpy as np
from scipy.optimize import linprog
from craftsman_T016_rroot import extreme_d, check_subtour, read_chp, cv_point, envelope_point
from craftsman_T020_rhoinf import even_subgraphs, certify_minmax


def all_tours(n, edges):
    """every connected Eulerian spanning multigraph with multiplicities in {0,1,2}: arrays (O, D) of edge bitmasks"""
    m = len(edges); full = (1 << n) - 1
    Os = []; Ds = []
    for O in even_subgraphs(n, edges):
        ev = [k for k in range(m) if not (O >> k) & 1]
        subs = np.arange(1 << len(ev), dtype=np.int64)
        D = np.zeros(len(subs), dtype=np.int64)
        for i, k in enumerate(ev):
            D |= ((subs >> i) & 1) << k
        pres = D | O
        # quick necessary condition: every vertex has an edge
        ok = np.ones(len(pres), dtype=bool)
        for v in range(n):
            mv = 0
            for k, e in enumerate(edges):
                if v in e:
                    mv |= 1 << k
            ok &= (pres & mv) != 0
        pres = pres[ok]; D = D[ok]
        if len(pres) == 0:
            continue
        good = connected_in(pres, full, n, edges)
        Os.append(np.full(int(good.sum()), O, dtype=np.int64)); Ds.append(D[good])
    return np.concatenate(Os), np.concatenate(Ds)


def connected_in(pres, S, n, edges):
    """boolean array: is (S, present edges inside S) connected"""
    inner = [(k, u, v) for k, (u, v) in enumerate(edges) if (S >> u) & 1 and (S >> v) & 1]
    start = S & (-S)
    reach = np.full(len(pres), start, dtype=np.int64)
    if bin(S).count('1') == 1:
        return np.ones(len(pres), dtype=bool)
    while True:
        changed = False
        for k, u, v in inner:
            bu, bv = 1 << u, 1 << v
            has = (pres >> k) & 1
            ru = (reach >> u) & 1; rv = (reach >> v) & 1
            new = (has & (ru ^ rv)).astype(bool)
            if new.any():
                reach[new] |= bu | bv; changed = True
        if not changed:
            break
    return reach == S


def tight_sets(n, edges, x, u):
    """all x-tight S with u not in S, |S| >= 2 (as bitmasks), sorted by size"""
    L = 1
    for v in x:
        L = L * v.denominator // gcd(L, v.denominator)
    S = np.arange(1, 1 << n, dtype=np.int64)
    S = S[((S >> u) & 1) == 0]
    tot = np.zeros(len(S), dtype=np.int64)
    for (a, b), xe in zip(edges, x):
        tot += (((S >> a) ^ (S >> b)) & 1) * int(xe * L)
    out = [int(s) for s in S[tot == 2 * L] if bin(int(s)).count('1') >= 2]
    return sorted(out, key=lambda s: bin(s).count('1'))


def mult_matrix(O, D, m):
    A = np.zeros((len(O), m), dtype=np.int8)
    for k in range(m):
        A[:, k] = ((O >> k) & 1) + 2 * ((D >> k) & 1)
    return A


class Inst:
    def __init__(self, name, n, edges, x):
        assert check_subtour(n, edges, x), "not a subtour point"
        self.name, self.n, self.edges, self.x = name, n, edges, x
        self.m = len(edges)
        self.O, self.D = all_tours(n, edges)
        self.A_all = mult_matrix(self.O, self.D, self.m)
        self._hier = {}

    def cols(self, u, hier=True):
        if not hier:
            return self.A_all
        if u not in self._hier:
            pres = self.O | self.D; keep = np.ones(len(pres), dtype=bool)
            for S in tight_sets(self.n, self.edges, self.x, u):
                idx = np.nonzero(keep)[0]
                if len(idx) == 0:
                    break
                good = connected_in(pres[idx], S, self.n, self.edges)
                keep[idx[~good]] = False
            self._hier[u] = self.A_all[keep]
        return self._hier[u]


def tstar_enum(A, z, rho0, tol=1e-9, maxit=500):
    """A: int8 (N x m) all admissible columns; z exact list.  min t: sum lam F <= t z.  exact certificates as in T016."""
    m = A.shape[1]
    live = [k for k in range(m) if z[k] > 0]; dead = [k for k in range(m) if z[k] == 0]
    if dead:
        A = A[(A[:, dead] == 0).all(axis=1)]
    if len(A) == 0:
        return dict(status='NO-COLUMNS', value=float('inf'))
    Al = A[:, live].astype(float); zf = np.array([float(z[k]) for k in live])
    pool = []; inpool = set()

    def add(cost):
        v = Al @ cost; j = int(v.argmin())
        if j not in inpool:
            inpool.add(j); pool.append(j); return float(v[j]), True
        return float(v[j]), False
    rs = np.random.RandomState(7)
    add(1.0 / zf)
    for _ in range(8):
        add((rs.rand(len(live)) + 0.05) / zf)
    it = 0
    while True:
        it += 1
        Fm = Al[pool].T; k = Fm.shape[1]
        Aub = np.hstack([Fm, -zf[:, None]]); c = np.zeros(k + 1); c[-1] = 1
        Aeq = np.ones((1, k + 1)); Aeq[0, -1] = 0
        res = linprog(c, A_ub=Aub, b_ub=np.zeros(len(live)), A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * (k + 1), method='highs-ds')
        assert res.status == 0, res.message
        t = res.fun; lam = res.x[:k]; y = np.clip(-res.ineqlin.marginals, 0, None)
        if t <= rho0 + tol:
            break
        val, new = add(y)
        if (not new) or val >= t - tol or it >= maxit:
            break
    if t <= rho0 + 1e-7:
        for Dn in (60, 1000, 10**5, 10**7, 10**9):
            lamF = [Fr(float(v)).limit_denominator(Dn) if v > 1e-10 else Fr(0) for v in lam]
            s = sum(lamF)
            if s == 0:
                continue
            ok = True
            for kk in live:
                if sum(l * int(A[pool[j], kk]) for j, l in enumerate(lamF) if l) > rho0 * z[kk] * s:
                    ok = False; break
            if ok:
                return dict(status='UPPER-CERT', value=float(t), it=it,
                            cert=[(l / s, tuple(int(a) for a in A[pool[j]])) for j, l in enumerate(lamF) if l])
        return dict(status='FLOAT-ONLY', value=float(t), it=it)
    best = None; Ai = A[:, live].astype(np.int64)
    for Lc in (10**3, 10**5, 10**7):
        ci = np.array([int(round(float(v) * Lc)) for v in y], dtype=np.int64)
        opt = int((Ai @ ci).min()); den = sum(Fr(int(ci[i])) * z[k] for i, k in enumerate(live))
        if den > 0:
            lb = Fr(opt) / den
            if best is None or lb > best[0]:
                best = (lb, [int(v) for v in ci], opt)
    if best and best[0] > rho0:
        return dict(status='LOWER-CERT', value=float(t), it=it, lb=best[0], cost=best[1], opt=best[2], live=live)
    return dict(status='FLOAT-ONLY', value=float(t), it=it, lb=best[0] if best else None)


def run_inst(I, masses, hier=True, certfile=None, roots=None, quiet=False):
    out = {}
    for mu in masses:
        rho0 = Fr(2) / (2 - mu); cnt = dict(total=0, upper=0, lower=0, flo=0); worst = 0.0; bad = []
        for u in (range(I.n) if roots is None else roots):
            A = I.cols(u, hier)
            idx = [k for k, e in enumerate(I.edges) if u in e]
            for d in extreme_d([I.x[k] for k in idx], mu):
                z = list(I.x)
                for k, dk in zip(idx, d):
                    z[k] = I.x[k] - dk
                r = tstar_enum(A, z, rho0); cnt['total'] += 1; worst = max(worst, r['value'])
                if r['status'] == 'UPPER-CERT':
                    cnt['upper'] += 1
                    if certfile is not None:
                        certfile.write(json.dumps(dict(inst=I.name, n=I.n, edges=I.edges, x=[str(v) for v in I.x], u=u, hier=hier,
                                                       mu=str(mu), d=[str(t) for t in d],
                                                       law=[[str(l), ''.join(map(str, F))] for l, F in r['cert']])) + "\n")
                elif r['status'] == 'LOWER-CERT':
                    cnt['lower'] += 1; bad.append((u, [str(t) for t in d], r['lb']))
                    if not quiet:
                        print(f"   !!! {'HT-R' if hier else 'R'} FAILS {I.name} mu={mu} u={u} d={[str(t) for t in d]}: t* >= {r['lb']} = "
                              f"{float(r['lb']):.6f} > {rho0}; cost {r['cost']} on live edges {[I.edges[k] for k in r['live']]} min={r['opt']}", flush=True)
                else:
                    cnt['flo'] += 1; bad.append((u, [str(t) for t in d], r['status']))
                    if not quiet:
                        print(f"   ??? {r['status']} {I.name} mu={mu} u={u} d={[str(t) for t in d]} value {r['value']}", flush=True)
        out[mu] = (cnt, worst, bad)
    return out


def hier_value(I, u):
    """exact min rho such that rho x dominates a law on tours hierarchical w.r.t. u  (d = 0)"""
    A = I.cols(u, True)
    L = 1
    for v in I.x:
        L = L * v.numerator // gcd(L, v.numerator)
    unit = np.array([int(L / v) for v in I.x], dtype=np.int64)
    M = np.unique(A.astype(np.int64) * unit[None, :], axis=0).T
    LB, UB = certify_minmax(M)[:2]
    return LB / L, UB / L


def named():
    out = [("prism", 6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)], [Fr(1, 2)] * 6 + [Fr(1)] * 3),
           ("K5/2", 5, list(itertools.combinations(range(5), 2)), [Fr(1, 2)] * 10)]
    for abc in ((0, 0, 1), (0, 1, 1), (1, 1, 1), (0, 0, 2), (0, 1, 2), (1, 1, 2), (1, 2, 2), (2, 2, 2), (0, 0, 4), (1, 2, 3)):
        n, e, x = envelope_point(*abc); out.append((f"E{abc} n={n}", n, e, x))
    return out


if __name__ == '__main__':
    mode = sys.argv[1]; M = [Fr(1, 2), Fr(2, 3)]
    here = os.path.dirname(os.path.abspath(__file__))
    if mode in ('named', 'strict12'):
        if mode == 'named':
            L = named()
        else:
            L = []
            for p in ((2, 7, 0, 9, 10, 11, 8, 1, 6, 3, 4, 5), (2, 7, 0, 11, 8, 9, 10, 1, 4, 5, 6, 3)):
                e, x = cv_point(12, p); L.append((f"strict N=12 {p}", 12, e, x))
        cf = open(os.path.join(here, f"craftsman_T027_htr_certs_{mode}.jsonl"), "w")
        for name, n, e, x in L:
            t0 = time.time(); I = Inst(name, n, e, x)
            vals = sorted(set(hier_value(I, u) for u in range(n)))
            o = run_inst(I, M, True, cf)
            print(f"{name}: tours {len(I.O)}; hierarchical per root {sorted(set(len(I.cols(u)) for u in range(n)))}; "
                  f"hierarchical value (LB,UB) over roots {[(str(a), str(b)) for a, b in vals]}; "
                  + "; ".join(f"mu={mu}: {o[mu][0]}" for mu in M) + f" [{time.time()-t0:.0f}s]", flush=True)
        cf.close()
    elif mode == 'chp':
        path, n = sys.argv[2], int(sys.argv[3])
        first = int(sys.argv[4]) if len(sys.argv) > 4 else 0; count = int(sys.argv[5]) if len(sys.argv) > 5 else 10**9
        V = read_chp(path, n)
        cf = gzip.open(os.path.join(here, f"craftsman_T027_htr_certs_chp{n}_{first}.jsonl.gz"), "wt")
        t0 = time.time(); tot = {mu: dict(total=0, upper=0, lower=0, flo=0) for mu in M}; done = 0
        from collections import Counter
        hv = Counter()
        for i, (edges, x) in list(enumerate(V))[first:first + count]:
            dens = sorted(set(f.denominator for f in x))
            I = Inst(f"CHP n={n} #{i}", n, edges, x)
            o = run_inst(I, M, True, cf); done += 1
            vals = [hier_value(I, u) for u in range(n)]
            assert all(a == b for a, b in vals), "hierarchical value not certified"
            hv[max(a for a, b in vals)] += 1
            for mu in M:
                for k in tot[mu]:
                    tot[mu][k] += o[mu][0][k]
            print(f"CHP n={n} #{i} m={len(edges)} denoms={dens}: tours {len(I.O)}; hier value max over roots {max(a for a, b in vals)}, "
                  f"min {min(a for a, b in vals)}; " + "; ".join(f"mu={mu}: {o[mu][0]}" for mu in M) + f" [{time.time()-t0:.0f}s]", flush=True)
        cf.close()
        print(f"# SUMMARY n={n} vertices {first}..{first+done-1}: " + "; ".join(f"mu={mu}: {tot[mu]}" for mu in M)
              + f"; histogram of max-over-roots hierarchical value: {dict((str(k), v) for k, v in sorted(hv.items()))} [{time.time()-t0:.0f}s]", flush=True)
    elif mode == 'masses':
        # compare plain R and HT-R at a grid of masses: does the hierarchy cost anything?
        path, n = sys.argv[2], int(sys.argv[3])
        count = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
        G = [Fr(1, 4), Fr(2, 7), Fr(1, 3), Fr(2, 5), Fr(3, 7), Fr(4, 9), Fr(1, 2)]
        if path == 'named':
            L = named()
        else:
            L = [(f"CHP n={n} #{i}", n, e, x) for i, (e, x) in enumerate(read_chp(path, n))][:count]
        diff = 0
        for name, nn, e, x in L:
            I = Inst(name, nn, e, x)
            a = run_inst(I, G, False, quiet=True); b = run_inst(I, G, True, quiet=True)
            sa = [a[mu][0]['total'] - a[mu][0]['upper'] for mu in G]; sb = [b[mu][0]['total'] - b[mu][0]['upper'] for mu in G]
            fl = sum(a[mu][0]['flo'] + b[mu][0]['flo'] for mu in G)
            ma = min([mu for mu, s in zip(G, sa) if s == 0 and all(t == 0 for m2, t in zip(G, sa) if m2 >= mu)], default=None)
            mb = min([mu for mu, s in zip(G, sb) if s == 0 and all(t == 0 for m2, t in zip(G, sb) if m2 >= mu)], default=None)
            diff += (ma != mb)
            print(f"{name}: failing pairs per mass {[str(g) for g in G]}: plain {sa}  hier {sb}; first all-certified mass: plain {ma}, hier {mb}"
                  f"{'   <-- hierarchy costs' if ma != mb else ''}; float-only {fl}", flush=True)
        print(f"# {len(L)} instances; {diff} where the grid-critical mass differs", flush=True)
