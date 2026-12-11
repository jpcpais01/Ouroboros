"""CRAFTSMAN T016: the critical root mass mu*(x) of the VISIONARY (T015).

mu*(x) := the least mu such that t*(x-d) = 2/(2-mu) for every root u and every extreme d of mass mu at u
          (R(4/3) says mu*(x) <= 1/2 for every subtour point x).
Method: at a trial mass mu every (u, extreme d) is either certified (exact rational convex combination of tours) or refuted
(exact integer cost c and exact Held-Karp optimum).  A refuting cost c with d = x on a set A of root edges and partial on f
crosses the root bound at   mu' = 2 (OPT - c.x + c(x_A) - c_f x(A)) / (OPT - 2 c_f).   We iterate mu -> max mu' (rounded to a
small denominator) until everything is certified, then re-test just below.  Output: mu_hi (all certified at mu_hi) and
mu_lo = mu_hi - 1/840 or so (some pair refuted at mu_lo):  mu_lo < mu*(x) <= mu_hi, both ends exact.
(Monotonicity of "R holds at mass mu" in mu is NOT proven; the bracket is what is certified.)
"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # own code directory (needed under python -I)
from fractions import Fraction as Fr
from craftsman_T016_rroot import tstar, extreme_d, envelope_point, check_subtour, read_chp, cv_point


def test_mass(n, edges, x, mu, pool, rng):
    """returns (all_certified, list of crossing masses from refutations, n_float_only)"""
    rho0 = Fr(2) / (2 - mu); cross = []; flo = 0; allc = True
    cx = None
    for u in range(n):
        idx = [k for k, e in enumerate(edges) if u in e]
        for d in extreme_d([x[k] for k in idx], mu):
            z = list(x)
            for k, dk in zip(idx, d):
                z[k] = x[k] - dk
            r = tstar(n, edges, z, pool, rho0, rng)
            if r['status'] == 'UPPER-CERT':
                continue
            allc = False
            if r['status'] == 'FLOAT-ONLY':
                flo += 1; continue
            c = {k: ci for k, ci in zip(r['live'], r['cost'])}
            OPT = r['opt']
            cdotx = sum(Fr(c.get(k, 0)) * x[k] for k in range(len(edges)))
            full = [k for k, dk in zip(idx, d) if dk == x[k] and dk > 0]
            part = [k for k, dk in zip(idx, d) if 0 < dk < x[k]]
            if len(part) != 1:
                continue
            f = part[0]; cf = c.get(f, 0)
            cA = sum(Fr(c.get(k, 0)) * x[k] for k in full); xA = sum(x[k] for k in full)
            if OPT - 2 * cf > 0:
                cross.append(2 * (OPT - cdotx + cA - cf * xA) / (OPT - 2 * cf))
    return allc, cross, flo


def mustar(name, n, edges, x, rng, start=Fr(1, 20), eps=Fr(1, 840)):
    assert check_subtour(n, edges, x)
    pool = set(); mu = start; trail = []
    for _ in range(30):
        ok, cross, flo = test_mass(n, edges, x, mu, pool, rng)
        trail.append((mu, ok))
        if ok:
            break
        nxt = max(cross) if cross else mu + Fr(1, 20)
        nxt = Fr(nxt).limit_denominator(240)
        if nxt <= mu:
            nxt = mu + Fr(1, 240)
        mu = min(nxt, Fr(1))
    hi = mu
    lo_ok, _, flo = test_mass(n, edges, x, hi - eps, pool, rng)
    status = "exact bracket" if (trail[-1][1] and not lo_ok and flo == 0) else "NOT bracketed"
    print(f"{name}: mu* in ({hi - eps}, {hi}]  -> mu* = {hi} = {float(hi):.5f}  [{status}; trail {[str(m) for m, _ in trail]}]", flush=True)
    return hi


if __name__ == '__main__':
    rng = random.Random(5); mode = sys.argv[1]
    if mode == 'named':
        e = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
        e5 = list(itertools.combinations(range(5), 2)); mustar("K5/2", 5, e5, [Fr(1, 2)] * 10, rng)
        for n in range(6, int(sys.argv[2]) + 1):
            for a in range(0, n):
                for b in range(a, n):
                    c = n - 6 - a - b
                    if c < b:
                        continue
                    nn, ee, x = envelope_point(a, b, c)
                    mustar(f"E({a},{b},{c}) n={nn}", nn, ee, x, rng)
    elif mode == 'chp':
        path, n, count = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        V = read_chp(path, n)
        for i, (edges, x) in enumerate(V[:count]):
            dens = sorted(set(f.denominator for f in x))
            mustar(f"CHP n={n} #{i} denoms={dens}", n, edges, x, rng)
