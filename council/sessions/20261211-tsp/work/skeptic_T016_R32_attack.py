"""SKEPTIC T016: attack on VISIONARY's R(3/2) (and R(4/3)) at EXTREME d, on instances the Visionary did not run.
R(rho): x subtour point, u vertex, 0<=d<=x on delta(u), d(delta(u)) = mu = 2-2/rho  ==>  rho (x-d) in Q.
For each instance: worst over (u, extreme d) of min{rho' : E[1_F] <= rho'(x-d)}; R(rho) holds at the instance iff worst == rho.
Tours: all connected Eulerian spanning multigraphs in supp(x), multiplicities 0,1,2 (Visionary's enumerator; multiplicity >=3
can be lowered by 2, so nothing is lost).  Float HiGHS LPs: evidence, no certificates.
usage: python3 skeptic_T016_R32_attack.py <family>   family in {half6, chain, ladder, cv8, nonhalf, half7}"""
import sys, itertools
import numpy as np
from visionary_T015_bridge_lp import tours, cut_rows, solve, extreme_d, cv_point, cubic_ham

def rootval(n, edges, x, F, mu):
    x = np.array(x, float); I = np.eye(len(edges)); worst = 0; at = None
    for u in range(n):
        idx = [i for i, e in enumerate(edges) if u in e]
        for d in extreme_d([x[i] for i in idx], mass=mu):
            xd = x.copy()
            for i, di in zip(idx, d): xd[i] -= di
            r = solve(F, I, xd)
            if r > worst: worst, at = r, (u, [edges[i] for i in idx], tuple(float(t) for t in d))
    return worst, at

def run(name, n, edges, x, mus=(0.5, 2/3)):
    C = cut_rows(n, edges); xv = np.array(x, float)
    assert (C @ xv).min() > 2 - 1e-9, name
    deg = np.zeros(n)
    for (u, v), xe in zip(edges, x): deg[u] += xe; deg[v] += xe
    assert abs(deg - 2).max() < 1e-9, name
    F = tours(n, edges); out = []; bad = False
    for mu in mus:
        w, at = rootval(n, edges, x, F, mu); lb = 2 / (2 - mu)
        flag = abs(w - lb) > 1e-6; bad |= flag
        out.append(f"mu={mu:.4f}: {w:.6f} (lb {lb:.6f})" + (f" *** FAILS at {at}" if flag else ""))
    print(name, f"n={n} m={len(edges)} tours={len(F)} |", "; ".join(out), flush=True)
    return bad

def half_points(n):
    """all 4-regular 4-edge-connected multigraphs on n labelled vertices (multiplicity<=2), up to isomorphism; as (edges,x)."""
    pairs = list(itertools.combinations(range(n), 2)); seen = set(); out = []
    def rec(i, mult, deg):
        if i == len(pairs):
            if all(d == 4 for d in deg): yield tuple(mult)
            return
        u, v = pairs[i]
        # prune: vertex u can no longer be fixed once all pairs with smaller index pass
        for k in (0, 1, 2):
            if deg[u] + k > 4 or deg[v] + k > 4: break
            deg[u] += k; deg[v] += k; mult.append(k)
            ok = True
            if v == n - 1 and deg[u] != 4: ok = False      # last pair containing u as smaller endpoint
            if ok: yield from rec(i + 1, mult, deg)
            deg[u] -= k; deg[v] -= k; mult.pop()
    perms = list(itertools.permutations(range(n)))
    for mult in rec(0, [], [0] * n):
        M = {p: k for p, k in zip(pairs, mult) if k}
        # 4-edge-connected
        ok = True
        for S in range(1, 1 << (n - 1)):
            if sum(k for (a, b), k in M.items() if ((S >> a) & 1) != ((S >> b) & 1)) < 4: ok = False; break
        if not ok: continue
        key = min(tuple(sorted((min(p[a], p[b]), max(p[a], p[b]), k) for (a, b), k in M.items())) for p in perms)
        if key in seen: continue
        seen.add(key); out.append(([e for e in M], [M[e] / 2 for e in M]))
    return out

def chainG(L):      # Heretic T014 counterexample graph: doubled 0=1, singles 02 07 16 17 67 27, doubled path 2=3=...=L+2 ; here L=4 -> 6
    E = {(0, 1): 1.0, (0, 2): .5, (0, 7): .5, (1, 6): .5, (1, 7): .5, (6, 7): .5, (2, 7): .5}
    assert L == 4
    for a, b in ((2, 3), (3, 4), (4, 5), (5, 6)): E[(a, b)] = 1.0
    return 8, list(E), list(E.values())

def chainGplus(L):  # parent graph: v adjacent to 0,1,2,(top); chain of L doubled edges from 2 to 'six'
    # vertices: 0,1,2, chain interior 3..L+1, six=L+2, seven=L+3, v=L+4
    six, seven, v = L + 2, L + 3, L + 4
    E = {(0, 1): .5, (0, 2): .5, (0, seven): .5, (1, six): .5, (1, seven): .5, (six, seven): .5,
         (0, v): .5, (1, v): .5, (2, v): .5, (seven, v): .5}
    for a in range(2, L + 2): E[(a, a + 1)] = 1.0
    return L + 5, list(E), list(E.values())

def ladder(k):      # circular ladder, rungs x=1, rails x=1/2
    E = {}
    for i in range(k):
        E[(i, k + i)] = 1.0
        E[tuple(sorted((i, (i + 1) % k)))] = .5
        E[tuple(sorted((k + i, k + (i + 1) % k)))] = .5
    return 2 * k, list(E), list(E.values())

if __name__ == "__main__":
    fam = sys.argv[1]; nbad = 0; tot = 0
    if fam.startswith("half"):
        n = int(fam[4:])
        for nn in range(3, n + 1) if n <= 6 else [n]:
            pts = half_points(nn)
            print(f"-- n={nn}: {len(pts)} half-integral points (4-regular 4-ec multigraphs up to iso)", flush=True)
            for gi, (e, x) in enumerate(pts):
                nbad += run(f"half n={nn} #{gi}", nn, e, x); tot += 1
    elif fam == "chain":
        n, e, x = chainG(4); nbad += run("Heretic chain graph G (L=4)", n, e, x, mus=(0.5, 2/3, 2 - 2/1.49)); tot += 1
        for L in (2, 4):
            n, e, x = chainGplus(L); nbad += run(f"Heretic parent G+ (L={L})", n, e, x, mus=(0.5, 2/3, 2 - 2/1.49)); tot += 1
    elif fam == "ladder":
        for k in (4, 5):
            n, e, x = ladder(k); nbad += run(f"circular ladder k={k}", n, e, x); tot += 1
    elif fam == "cv8":
        for gi, pm in enumerate(cubic_ham(8)):
            for a in (0.5, 1/3, 0.6, 0.9):
                edges, x = cv_point(8, pm, a)
                if (cut_rows(8, edges) @ np.array(x)).min() < 2 - 1e-9: continue
                nbad += run(f"CV8 #{gi} {pm} a={a:.3f}", 8, edges, x, mus=(2/3,)); tot += 1
    elif fam == "nonhalf":
        from visionary_T015_nonhalf_vertices import vertices
        for n, trials in ((9, 1500), (10, 3000)):
            for supp in vertices(n, trials, 1):
                if len(supp) > 16: print("skip m=", len(supp)); continue
                nbad += run(f"non-half vertex n={n}", n, [e for e, f in supp], [float(f) for e, f in supp], mus=(2/3,)); tot += 1
    print(f"== family {fam}: {tot} instances, {nbad} with a failure of the root bound at some tested mu")
