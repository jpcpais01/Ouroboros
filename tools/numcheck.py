#!/usr/bin/env python3
"""numcheck: test an identity LHS == RHS numerically to high precision, and DIAGNOSE a failure.

Never just says "no". It reports how many digits agree, at how many points, and when the two sides
disagree it looks at the SHAPE of the disagreement:
  * agreement to ~working precision      -> identity holds numerically (evidence, not proof)
  * constant ratio RHS/LHS (e.g. -1, 2, pi, 1/2, sqrt(2)) -> a missing sign or factor; it tries to name it
  * constant difference                  -> a missing additive constant; it tries to name it
  * ratio that varies like a power of a variable -> a wrong exponent
  * fails only at some points            -> branch cuts, poles, or a domain restriction
  * wrong everywhere with no pattern     -> the claim is probably false

Usage examples:
  numcheck.py "zeta(2)" "pi**2/6"
  numcheck.py "sum(1/k**2 for k in range(1,n+1))" "pi**2/6 - polygamma(1,n+1)" --var n:int:1:200
  numcheck.py "gamma(x)*gamma(1-x)" "pi/sin(pi*x)" --var x:0.01:0.99
  numcheck.py "besselj(0,x)" "quad(lambda t: cos(x*sin(t)),[0,pi])/pi" --var x:-10:10 --dps 40
Expressions are Python evaluated with every mpmath function in scope (pi, e, zeta, gamma, quad, nsum,
besselj, hyp2f1, polylog, ...). Variables: name:lo:hi (real), name:int:lo:hi, name:complex:r (|z|<r).
"""
import argparse, random, sys
import mpmath as mp


def parse_var(spec):
    parts = spec.split(":")
    name = parts[0]
    if parts[1] == "int":
        return name, ("int", int(parts[2]), int(parts[3]))
    if parts[1] == "complex":
        return name, ("complex", float(parts[2]))
    return name, ("real", parts[1], parts[2])


def sample(kind, rng):
    if kind[0] == "int":
        return rng.randint(kind[1], kind[2])
    if kind[0] == "complex":
        r = kind[1] * mp.sqrt(mp.mpf(rng.random()))
        return mp.mpc(r * mp.cos(2 * mp.pi * rng.random()), r * mp.sin(2 * mp.pi * rng.random()))
    lo, hi = mp.mpf(kind[1]), mp.mpf(kind[2])
    return lo + (hi - lo) * mp.mpf(rng.random())


def ev(expr, env):
    ns = {k: getattr(mp, k) for k in dir(mp) if not k.startswith("_")}
    ns.update(env)
    return eval(expr, ns)


def digits(a, b):
    d = abs(a - b)
    s = max(abs(a), abs(b))
    if d == 0:
        return mp.mp.dps
    if s == 0:
        return float(-mp.log10(d))
    return float(-mp.log10(d / s))


def name_const(x, tol):
    """Try to recognise a constant (ratio or difference)."""
    if abs(mp.im(x)) > tol:
        return None
    x = mp.re(x)
    cands = {"1": 1, "-1": -1, "2": 2, "1/2": mp.mpf(1) / 2, "-2": -2, "-1/2": -mp.mpf(1) / 2,
             "pi": mp.pi, "1/pi": 1 / mp.pi, "2*pi": 2 * mp.pi, "1/(2*pi)": 1 / (2 * mp.pi), "pi/2": mp.pi / 2,
             "pi**2": mp.pi ** 2, "sqrt(2)": mp.sqrt(2), "1/sqrt(2)": 1 / mp.sqrt(2), "sqrt(pi)": mp.sqrt(mp.pi),
             "e": mp.e, "1/e": 1 / mp.e, "log(2)": mp.log(2), "i": 1j, "-i": -1j, "0": 0, "4": 4, "1/4": 0.25}
    for k, v in cands.items():
        if abs(x - v) < tol * max(1, abs(x)):
            return k
    try:
        g = mp.identify(x, ["pi", "pi**2", "log(2)", "sqrt(2)", "sqrt(3)", "e", "euler"], tol=tol)
        return g
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lhs"); ap.add_argument("rhs")
    ap.add_argument("--var", action="append", default=[], help="name:lo:hi | name:int:lo:hi | name:complex:r")
    ap.add_argument("--dps", type=int, default=50, help="working precision in digits (default 50)")
    ap.add_argument("--points", type=int, default=12)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    mp.mp.dps = a.dps
    rng = random.Random(a.seed)
    vars_ = [parse_var(v) for v in a.var]
    npts = a.points if vars_ else 1
    rows, errors = [], []
    for _ in range(npts):
        env = {n: sample(k, rng) for n, k in vars_}
        try:
            L, R = mp.mpmathify(ev(a.lhs, env)), mp.mpmathify(ev(a.rhs, env))
            rows.append((env, L, R))
        except Exception as e:  # report, keep going
            errors.append((env, f"{type(e).__name__}: {e}"))
    if not rows:
        print("VERDICT: could not evaluate at any point.")
        for env, e in errors[:5]:
            print(f"  at {fmt(env)}: {e}")
        return 2
    target = a.dps - 8  # digits we expect if the identity holds
    dg = [digits(L, R) for _, L, R in rows]
    good = [d >= target for d in dg]
    worst = min(range(len(rows)), key=lambda i: dg[i])
    print(f"Precision: {a.dps} digits; {len(rows)} point(s) evaluated" + (f", {len(errors)} failed to evaluate" if errors else ""))
    print(f"Digits of agreement: min {min(dg):.1f}, max {max(dg):.1f} (expect >= {target} if the identity holds)")
    env, L, R = rows[worst]
    print(f"Worst point: {fmt(env)}\n  LHS = {mp.nstr(L, 20)}\n  RHS = {mp.nstr(R, 20)}\n  LHS-RHS = {mp.nstr(L - R, 8)}")
    if all(good):
        print("VERDICT: HOLDS NUMERICALLY at every tested point (strong evidence, not a proof).")
        if not vars_:
            print("  (No variables: a single number was compared. Consider also an independent evaluation route.)")
        return 0
    if any(good):
        bad = [rows[i][0] for i in range(len(rows)) if not good[i]]
        print(f"VERDICT: FAILS AT SOME POINTS ONLY ({good.count(False)}/{len(rows)} fail). Suspect a branch cut, pole, "
              "domain restriction, or slow/unconverged numerics (sum/integral). Failing points:")
        for e in bad[:6]:
            print(f"  {fmt(e)}")
        return 1
    tol = mp.mpf(10) ** (-(a.dps // 2))
    ratios = [R / L if L != 0 else None for _, L, R in rows]
    diffs = [R - L for _, L, R in rows]
    print("VERDICT: FAILS AT EVERY POINT. Shape of the discrepancy:")
    if not vars_:
        L, R = rows[0][1], rows[0][2]
        print(f"  single numbers: RHS-LHS = {mp.nstr(R - L, 25)}" + (f"  (looks like {name_const(R - L, tol)})" if name_const(R - L, tol) else ""))
        if L != 0:
            print(f"                  RHS/LHS = {mp.nstr(R / L, 25)}" + (f"  (looks like {name_const(R / L, tol)})" if name_const(R / L, tol) else ""))
        print(f"  relative error {mp.nstr(abs(R - L) / max(abs(L), abs(R)), 3)}. Add a free variable to the claim if it has one: a"
              " family of numbers says far more than a single number.")
        return 1
    if all(r is not None for r in ratios) and all(abs(r - ratios[0]) < tol * max(1, abs(ratios[0])) for r in ratios):
        nm = name_const(ratios[0], tol)
        print(f"  RHS/LHS is CONSTANT = {mp.nstr(ratios[0], 25)}" + (f"  (looks like {nm})" if nm else ""))
        print("  -> the identity is right up to a constant factor: look for a missing sign, factor of 2, pi, normalisation.")
        return 1
    if all(abs(d - diffs[0]) < tol * max(1, abs(diffs[0])) for d in diffs):
        nm = name_const(diffs[0], tol)
        print(f"  RHS-LHS is CONSTANT = {mp.nstr(diffs[0], 25)}" + (f"  (looks like {nm})" if nm else ""))
        print("  -> missing additive constant (an integration constant, a boundary term, a k=0 term?).")
        return 1
    # power-law ratio in a single real/int variable
    if len(vars_) == 1 and vars_[0][1][0] != "complex" and all(r is not None for r in ratios):
        n = vars_[0][0]
        pts = [(env[n], r) for (env, _, _), r in zip(rows, ratios) if env[n] > 0 and mp.re(r) > 0 and abs(mp.im(r)) < tol]
        if len(pts) >= 3:
            (x1, r1), (x2, r2) = min(pts, key=lambda p: p[0]), max(pts, key=lambda p: p[0])
            if x1 != x2:
                k = mp.log(mp.re(r2) / mp.re(r1)) / mp.log(mp.mpf(x2) / x1)
                c = mp.re(r1) / mp.mpf(x1) ** k
                fit = all(abs(mp.re(r) / (c * mp.mpf(x) ** k) - 1) < mp.mpf("1e-8") for x, r in pts)
                if fit:
                    print(f"  RHS/LHS ~ {mp.nstr(c, 12)} * {n}^{mp.nstr(k, 12)} exactly at every point")
                    print("  -> wrong power of " + n + " (an off-by-one exponent or a missing factor of " + n + ").")
                    return 1
    rel = [abs(d) / max(abs(L), abs(R), mp.mpf(10) ** -a.dps) for d, (_, L, R) in zip(diffs, rows)]
    print(f"  ratio not constant, difference not constant; relative error ranges {mp.nstr(min(rel), 3)} .. {mp.nstr(max(rel), 3)}")
    if max(rel) < 1e-3:
        print("  -> SMALL but real discrepancy: maybe a missing higher-order term, or numerics not converged "
              "(raise --dps, check sums/integrals).")
    else:
        print("  -> O(1) discrepancy with no simple pattern: the claim is most likely FALSE as stated. "
              "Check the statement (and the test code) before dropping it.")
    for (env, L, R), r in list(zip(rows, ratios))[:5]:
        print(f"    {fmt(env)}  RHS/LHS = {mp.nstr(r, 10) if r is not None else 'LHS=0'}")
    return 1


def fmt(env):
    return ", ".join(f"{k}={mp.nstr(v, 8) if not isinstance(v, int) else v}" for k, v in env.items()) or "(no variables)"


if __name__ == "__main__":
    sys.exit(main())
