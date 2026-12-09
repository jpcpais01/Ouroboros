#!/usr/bin/env python3
"""symcheck: symbolic mathematics with diagnostic feedback (SymPy).

Subcommands
  eq LHS RHS        Is LHS == RHS? Reports the RESIDUAL LHS-RHS after simplification. If it is not zero,
                    shows the residual factored, the ratio LHS/RHS, whether the residual is a constant, and a
                    numeric spot check that tells "SymPy could not simplify it" apart from "it is really not zero".
  simplify EXPR     simplify / factor / expand / trigsimp side by side.
  series EXPR VAR [POINT] [ORDER]
  limit EXPR VAR POINT [+|-]
  solve EXPR VAR    solve EXPR = 0 (use "Eq(a,b)" for equations)
  integrate EXPR VAR [LO HI]
  sum EXPR VAR LO HI
  diff EXPR VAR [N]

Options: --assume "x:positive" "n:integer,positive" ... gives symbols assumptions (they matter: sqrt(x**2)=x only
for x>=0). Symbols are created automatically for any free name. Use SymPy syntax: pi, E, I, oo, sqrt, exp, log,
gamma, zeta, binomial, factorial, Sum, Integral, besselj, ...

Examples
  symcheck.py eq "sin(x)**2+cos(x)**2" "1"
  symcheck.py eq "Sum(k**3,(k,1,n)).doit()" "(n*(n+1)/2)**2" --assume n:integer,positive
  symcheck.py series "1/(1-x-x**2)" x 0 10
  symcheck.py limit "(1+1/n)**n" n oo
"""
import argparse, random, sys
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor


def build_locals(assume):
    loc = {}
    for spec in assume or []:
        name, _, props = spec.partition(":")
        kw = {p.strip(): True for p in props.split(",") if p.strip()}
        loc[name.strip()] = sp.Symbol(name.strip(), **kw)
    return loc


def P(s, loc):
    return parse_expr(s, local_dict=dict(loc), transformations=standard_transformations + (convert_xor,))


def numeric_probe(expr, trials=8, seed=0):
    """Evaluate a residual at random points: returns max |value| and a sample, or None if not evaluable."""
    rng = random.Random(seed)
    syms = sorted(expr.free_symbols, key=str)
    vals = []
    for _ in range(trials):
        sub = {}
        for s in syms:
            if s.is_integer:
                sub[s] = rng.randint(1, 12)
            elif s.is_positive or s.is_nonnegative:
                sub[s] = sp.Rational(rng.randint(1, 400), 100)
            else:
                sub[s] = sp.Rational(rng.randint(-300, 300), 100) or sp.Rational(1, 7)
        try:
            v = complex(sp.N(expr.subs(sub), 30))
            vals.append((sub, v))
        except Exception:
            continue
    if not vals:
        return None
    return max(abs(v) for _, v in vals), vals


def cmd_eq(lhs, rhs, loc):
    L, R = P(lhs, loc), P(rhs, loc)
    res = sp.simplify(L - R)
    print(f"LHS = {L}\nRHS = {R}")
    if res == 0:
        print("RESIDUAL LHS-RHS simplifies to 0.\nVERDICT: EQUAL (symbolic). Note: valid under the stated assumptions; "
              "SymPy's simplify is not a proof assistant, so for a load-bearing step also numcheck or Lean it.")
        return 0
    print(f"RESIDUAL LHS-RHS = {res}")
    try:
        print(f"  factored: {sp.factor(res)}")
    except Exception:
        pass
    if not res.free_symbols:
        print(f"  the residual is a CONSTANT = {res} ~ {sp.N(res, 20)}")
    if R != 0:
        try:
            ratio = sp.simplify(L / R)
            print(f"  LHS/RHS = {ratio}" + ("   <- CONSTANT: a missing factor or sign" if not ratio.free_symbols else ""))
        except Exception:
            pass
    probe = numeric_probe(res)
    if probe is None:
        print("VERDICT: NOT SHOWN EQUAL; residual could not be evaluated numerically.")
        return 1
    mx, vals = probe
    if mx < 1e-20:
        print(f"  numeric probe: residual ~ 0 at {len(vals)} random points (max |r| = {mx:.1e}).")
        print("VERDICT: PROBABLY EQUAL, SymPy just could not simplify the residual to 0. Try rewriting (e.g. .rewrite(exp)),"
              " other assumptions, or numcheck at high precision.")
        return 0
    sub, v = max(vals, key=lambda t: abs(t[1]))
    print(f"  numeric probe: residual is NONZERO, e.g. {v:.6g} at {dict((str(k), str(x)) for k, x in sub.items())}")
    print("VERDICT: NOT EQUAL as stated. Read the residual: a single clean term is often exactly the missing piece.")
    return 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd")
    ap.add_argument("args", nargs="*")
    ap.add_argument("--assume", nargs="*", default=[])
    a = ap.parse_args()
    loc = build_locals(a.assume)
    A = a.args
    try:
        if a.cmd == "eq":
            return cmd_eq(A[0], A[1], loc)
        e = P(A[0], loc)
        if a.cmd == "simplify":
            for name, f in [("simplify", sp.simplify), ("factor", sp.factor), ("expand", sp.expand), ("trigsimp", sp.trigsimp)]:
                try:
                    print(f"{name:9s}: {f(e)}")
                except Exception as ex:
                    print(f"{name:9s}: failed ({ex})")
        elif a.cmd == "series":
            v = P(A[1], loc); x0 = P(A[2], loc) if len(A) > 2 else 0; n = int(A[3]) if len(A) > 3 else 8
            print(sp.series(e, v, x0, n))
        elif a.cmd == "limit":
            v = P(A[1], loc); x0 = P(A[2], loc); d = A[3] if len(A) > 3 else "+-"
            if d == "+-":
                l1, l2 = sp.limit(e, v, x0, "+"), sp.limit(e, v, x0, "-")
                print(f"from +: {l1}\nfrom -: {l2}" + ("" if l1 == l2 else "\nNOTE: one-sided limits DIFFER"))
            else:
                print(sp.limit(e, v, x0, d))
        elif a.cmd == "solve":
            print(sp.solve(e, P(A[1], loc), dict=True))
        elif a.cmd == "integrate":
            v = P(A[1], loc)
            r = sp.integrate(e, (v, P(A[2], loc), P(A[3], loc))) if len(A) > 3 else sp.integrate(e, v)
            print(r)
            if r.has(sp.Integral):
                print("NOTE: SymPy left an unevaluated Integral: no closed form found (not a proof there is none).")
        elif a.cmd == "sum":
            v = P(A[1], loc)
            r = sp.summation(e, (v, P(A[2], loc), P(A[3], loc)))
            print(sp.simplify(r))
        elif a.cmd == "diff":
            print(sp.simplify(sp.diff(e, P(A[1], loc), int(A[2]) if len(A) > 2 else 1)))
        else:
            ap.error(f"unknown subcommand {a.cmd}")
    except IndexError:
        ap.error("missing arguments for " + a.cmd)
    except Exception as ex:
        print(f"ERROR in {a.cmd}: {type(ex).__name__}: {ex}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
