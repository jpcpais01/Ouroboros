"""VISIONARY T015: find NON-half-integral vertices of the subtour polytope (n=9,10) by random LPs, then run the
bridge tests (rho_CV, rho_T, cap-4, no-doubling, rooted half-unit) on them.  Float LP, fractions recovered by rounding."""
import itertools, sys, random
import numpy as np
from fractions import Fraction
from scipy.optimize import linprog
from visionary_T015_bridge_lp import analyse, cut_rows

def vertices(n, trials, seed):
    rng = random.Random(seed)
    E = list(itertools.combinations(range(n), 2)); m = len(E)
    C = cut_rows(n, E)
    sizes = C.sum(axis=1)
    Aeq = np.array([[1.0 if v in e else 0.0 for e in E] for v in range(n)])
    found = {}
    for t in range(trials):
        mode = rng.choice(("unif", "small", "eucl"))
        if mode == "unif": c = [rng.random() for _ in E]
        elif mode == "small": c = [rng.choice((1, 2, 3, 5)) + 1e-3 * rng.random() for _ in E]
        else:
            P = [(rng.random(), rng.random()) for _ in range(n)]
            c = [((P[a][0]-P[b][0])**2 + (P[a][1]-P[b][1])**2) ** .5 for a, b in E]
        r = linprog(c, A_ub=-C, b_ub=-2 * np.ones(len(C)), A_eq=Aeq, b_eq=2 * np.ones(n), bounds=[(0, 1)] * m, method="highs-ds")
        if r.status != 0: continue
        fr = [Fraction(v).limit_denominator(12) for v in r.x]
        if max(abs(float(f) - v) for f, v in zip(fr, r.x)) > 1e-7: continue
        den = max(f.denominator for f in fr)
        if den <= 2: continue
        supp = tuple((e, f) for e, f in zip(E, fr) if f > 0)
        key = tuple(sorted(str(f) for e, f in supp)), len(supp)
        found.setdefault(key, supp)
    return list(found.values())

if __name__ == "__main__":
    n = int(sys.argv[1]); trials = int(sys.argv[2])
    vs = vertices(n, trials, 1)
    print(f"n={n}: {len(vs)} non-half-integral LP vertices (distinct value multisets) from {trials} random costs", flush=True)
    for supp in vs:
        edges = [e for e, f in supp]; x = [float(f) for e, f in supp]
        if len(edges) > 17: print("skip m=", len(edges)); continue
        vals = sorted(set(str(f) for e, f in supp))
        analyse(f"vertex values {vals}", n, edges, x)
