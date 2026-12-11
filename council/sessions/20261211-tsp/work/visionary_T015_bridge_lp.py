"""VISIONARY T015: the bridge from half-integral to general x, tested on Carr-Vempala points
   x_a = chi_M + a chi_M1 + (1-a) chi_M2   (cubic Hamiltonian support, cycle edges alternate a, 1-a)
and on a few non-cubic points.  Exact enumeration of connected Eulerian spanning multigraphs F in supp(x)
(edge multiplicities 0,1,2), float LPs (HiGHS).  Quantities, per point x:
  rho_CV      = min rho : E[1_F] <= rho x                      (Goemans / Carr-Vempala dominance)
  rho_T       = min rho : E|F cap delta(S)| <= 2 rho  for all x-tight S     (crossing form)
  rho_T_cap4  = same, tours restricted to cross EVERY tight set 2 or 4 times     (conjecture H_gen)
  rho_CV_nd   = rho_CV with multiplicity of e capped by ceil(2 x_e)   ("inside ceil(2x)", no doubling of light edges)
  root        = max over roots u and extreme d (0<=d<=x on delta(u), d(delta(u))=1/2) of
                min rho : E[1_F] <= rho (x-d)      (Conjecture R(4/3): this equals 4/3 always; it is >= 4/3 trivially)
"""
import itertools, sys, math
import numpy as np
from scipy.optimize import linprog

def tours(n, edges):
    m = len(edges)
    B = np.zeros((m, n), dtype=np.int16)
    for i, (u, v) in enumerate(edges):
        B[i, u] += 1; B[i, v] += 1
    out = []
    # split enumeration into chunks over the first few coordinates to bound memory
    head = max(0, m - 11)
    tailgrid = np.array(list(itertools.product((0, 1, 2), repeat=m - head)), dtype=np.int16)
    tdeg = tailgrid @ B[head:]
    for hd in itertools.product((0, 1, 2), repeat=head):
        hdv = np.array(hd, dtype=np.int16)
        d0 = hdv @ B[:head] if head else np.zeros(n, dtype=np.int16)
        deg = tdeg + d0
        ok = np.all((deg % 2 == 0) & (deg > 0), axis=1)
        for row in tailgrid[ok]:
            mult = np.concatenate([hdv, row])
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

def cut_rows(n, edges):
    rows = []
    for mask in range(1, 2 ** (n - 1)):
        rows.append([1.0 if ((mask >> u) & 1) != ((mask >> v) & 1) else 0.0 for (u, v) in edges])
    return np.array(rows)

def solve(F, rows, rhs):
    N = len(F)
    if N == 0: return float('inf')
    A = np.hstack([np.array(rows) @ F.T, -np.array(rhs)[:, None]])
    c = np.zeros(N + 1); c[-1] = 1
    Aeq = np.ones((1, N + 1)); Aeq[0, -1] = 0
    r = linprog(c, A_ub=A, b_ub=np.zeros(len(A)), A_eq=Aeq, b_eq=[1], bounds=[(0, None)] * (N + 1), method="highs")
    return r.fun if r.status == 0 else float('inf')

def extreme_d(xu, mass=0.5):
    """vertices of {0<=d<=xu, sum d = mass} (xu = x-values of edges at u)."""
    k = len(xu); res = set()
    for frac in range(k):
        others = [i for i in range(k) if i != frac]
        for full in itertools.product((0, 1), repeat=k - 1):
            d = [0.0] * k
            for i, f in zip(others, full): d[i] = xu[i] * f
            rest = mass - sum(d)
            if -1e-12 <= rest <= xu[frac] + 1e-12:
                d[frac] = max(rest, 0.0)
                res.add(tuple(round(t, 10) for t in d))
    return sorted(res)

def analyse(name, n, edges, x, F=None, C=None, verbose=True, do_root=True):
    x = np.array(x, dtype=float); m = len(edges)
    if C is None: C = cut_rows(n, edges)
    cv = C @ x
    if cv.min() < 2 - 1e-9: return None                       # not a subtour point
    deg = np.zeros(n)
    for (u, v), xe in zip(edges, x): deg[u] += xe; deg[v] += xe
    if np.abs(deg - 2).max() > 1e-9: return None
    if F is None: F = tours(n, edges)
    tight = C[np.abs(cv - 2) < 1e-9]
    I = np.eye(m)
    rhoCV = solve(F, I, x)
    rhoT = solve(F, tight, [2.0] * len(tight))
    cross = F @ tight.T
    F4 = F[cross.max(axis=1) <= 4 + 1e-9]
    rhoT4 = solve(F4, tight, [2.0] * len(tight))
    cap = np.ceil(2 * x - 1e-9)
    Fnd = F[np.all(F <= cap + 1e-9, axis=1)]
    rhoCVnd = solve(Fnd, I, x)
    worst = 0.0; worst_at = None
    if do_root:
        for u in range(n):
            idx = [i for i, e in enumerate(edges) if u in e]
            for d in extreme_d([x[i] for i in idx]):
                xd = x.copy()
                for i, di in zip(idx, d): xd[i] -= di
                r = solve(F, I, xd)
                if r > worst: worst, worst_at = r, (u, d)
    if verbose:
        print(f"{name}: n={n} m={m} tours={len(F)} tight={len(tight)} | rho_CV={rhoCV:.5f} rho_T={rhoT:.5f} "
              f"rho_T_cap4={rhoT4:.5f} rho_CV_nd={rhoCVnd:.5f} | root={worst:.5f} at {worst_at}", flush=True)
    return rhoCV, rhoT, rhoT4, rhoCVnd, worst

def cubic_ham(n):
    """all (cycle 0..n-1, perfect matching of chords) up to dihedral symmetry; returns list of matchings."""
    def pms(vs):
        if not vs: yield []; return
        a = vs[0]
        for b in vs[1:]:
            if (b - a) % n in (1, n - 1): continue
            rest = [v for v in vs if v not in (a, b)]
            for pm in pms(rest): yield [(a, b)] + pm
    seen = set(); out = []
    for pm in pms(list(range(n))):
        best = None
        for r in range(0, n, 2):                 # rotations by even steps and reflections preserving the a/1-a alternation up to swap
            for s in (1, -1):
                for sh in (0, 1):
                    img = tuple(sorted(tuple(sorted(((s * a + r + sh) % n, (s * b + r + sh) % n))) for a, b in pm))
                    key = (sh if s == 1 else (sh + 1) % 2, img)   # keep track of alternation swap crudely
                    if best is None or img < best: best = img
        if best in seen: continue
        seen.add(best); out.append(pm)
    return out

def cv_point(n, pm, a):
    edges = [(i, (i + 1) % n) for i in range(n)] + list(pm)
    x = [a if i % 2 == 0 else 1 - a for i in range(n)] + [1.0] * len(pm)
    return edges, x

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "cv8"
    if which.startswith("cv"):
        n = int(which[2:])
        avals = [1/2, 1/3, 2/3, 1/4, 3/4, 1/5, 4/5, 2/5, 3/5, 0.37, 0.63, 0.1, 0.9]
        summary = {}
        for gi, pm in enumerate(cubic_ham(n)):
            edges, _ = cv_point(n, pm, 0.5)
            C = cut_rows(n, edges); F = None
            for a in avals:
                _, x = cv_point(n, pm, a)
                if (C @ np.array(x)).min() < 2 - 1e-9: continue
                if F is None: F = tours(n, edges)
                res = analyse(f"G{gi} M={pm} a={a:.4f}", n, edges, x, F=F, C=C)
                key = round(a, 4)
                old = summary.get(key, (0, 0, 0, 0, 0, 0))
                summary[key] = tuple(max(o, r) for o, r in zip(old[:5], res)) + (old[5] + 1,)
        print("\nSUMMARY  a : max rho_CV, max rho_T, max rho_T_cap4, max rho_CV_nd, max root, #feasible points")
        for a in sorted(summary): print(a, " ".join(f"{t:.5f}" for t in summary[a][:5]), summary[a][5])
    elif which == "misc":
        # K6 uniform 2/5
        # K5 with a non-half-integral interior point: 0.6*(uniform 1/2) + 0.4*(Hamiltonian cycle 0-1-2-3-4)
        e = list(itertools.combinations(range(5), 2))
        x = [0.6 * 0.5 + (0.4 if (b - a) % 5 in (1, 4) else 0.0) for a, b in e]; analyse("K5 0.6*half+0.4*C5", 5, e, x)
        # K_{3,3} x=2/3
        e = [(i, 3 + j) for i in range(3) for j in range(3)]; analyse("K33 x=2/3", 6, e, [2 / 3] * 9)
        # Hamiltonian cycle C6 (x=1): rooted form on an integral point
        e = [(i, (i + 1) % 6) for i in range(6)]; analyse("C6 x=1", 6, e, [1.0] * 6)
        # mixture: 0.7*C6 + 0.3*(triangle prism half point) on the prism+cycle support
        # prism half point
        e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]; analyse("prism half", 6, e, [.5]*6+[1]*3)
        # envelope E_1 (n=9)
        n = 9; e = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5)]; x = [.5]*6
        for i in range(3):
            e += [(i, 6 + i), (6 + i, 3 + i)]; x += [1, 1]
        analyse("envelope E_1", n, e, x)
