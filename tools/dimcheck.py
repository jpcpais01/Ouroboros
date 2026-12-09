#!/usr/bin/env python3
"""dimcheck: dimensional analysis for physics formulas, with diagnostics.

Give the formula (an expression, or an equation "LHS = RHS") and the dimensions of its symbols in base
units M (mass), L (length), T (time), I (current), K (temperature), N (amount). Known constants are built in:
c, hbar, h, G, k_B, e_charge, eps0, mu0, m_e, m_p, N_A.

It checks every rule and reports exactly where it breaks:
  * all terms of a sum (and both sides of an equation) must have the same dimension -> lists each term's dimension
  * arguments of exp, log, sin, cos, ... must be dimensionless -> names the offending argument
  * prints the dimension of the whole expression
Use it with limiting cases (symcheck.py limit/series) and symmetry checks as the physics sanity kit.

Examples
  dimcheck.py "E = m*c**2" --dim E=M*L**2/T**2 m=M
  dimcheck.py "x = A*cos(omega*t) + v*t" --dim x=L A=L omega=1/T t=T v=L/T
  dimcheck.py "hbar*c/G" --dim          # what is the dimension of this? (Planck mass squared)
"""
import argparse, sys
import sympy as sp

M, L, T, I, K, N = sp.symbols("M L T I K N", positive=True)
BASE = {"M": M, "L": L, "T": T, "I": I, "K": K, "N": N}
CONST = {
    "c": L / T, "hbar": M * L**2 / T, "h": M * L**2 / T, "G": L**3 / (M * T**2), "k_B": M * L**2 / (T**2 * K),
    "e_charge": I * T, "eps0": I**2 * T**4 / (M * L**3), "mu0": M * L / (T**2 * I**2), "m_e": M, "m_p": M,
    "N_A": 1 / N,
}
TRANSCENDENTAL = (sp.exp, sp.log, sp.sin, sp.cos, sp.tan, sp.sinh, sp.cosh, sp.tanh, sp.asin, sp.acos, sp.atan,
                  sp.gamma, sp.zeta, sp.erf, sp.besselj)


class DimError(Exception):
    pass


def show(d):
    d = sp.simplify(d)
    return "dimensionless" if d == 1 else str(d)


def dim(e, dims, problems, where="expression"):
    if e.is_Number or e in (sp.pi, sp.E, sp.I):
        return sp.Integer(1)
    if e.is_Symbol:
        n = str(e)
        if n in dims:
            return dims[n]
        if n in CONST:
            return CONST[n]
        problems.append(f"symbol '{n}' has no declared dimension (assumed dimensionless; declare it with --dim)")
        dims[n] = sp.Integer(1)
        return dims[n]
    if e.is_Add:
        ds = [(t, dim(t, dims, problems, where)) for t in e.args]
        first = sp.simplify(ds[0][1])
        if any(sp.simplify(d / first) != 1 for _, d in ds):
            problems.append(f"SUM with mismatched terms in {where}:\n" +
                            "\n".join(f"      {str(t):40s} [{show(d)}]" for t, d in ds))
        return first
    if e.is_Mul:
        out = sp.Integer(1)
        for t in e.args:
            out *= dim(t, dims, problems, where)
        return out
    if e.is_Pow:
        b, x = e.args
        dx = dim(x, dims, problems, where)
        if sp.simplify(dx) != 1:
            problems.append(f"EXPONENT '{x}' is not dimensionless [{show(dx)}] in {e}")
        db = dim(b, dims, problems, where)
        if sp.simplify(db) == 1:
            return sp.Integer(1)
        if not x.is_number:
            problems.append(f"dimensionful base '{b}' [{show(db)}] raised to a symbolic power '{x}'")
            return db
        return db**x
    if isinstance(e, sp.Function) or e.func in TRANSCENDENTAL:
        for arg in e.args:
            da = dim(arg, dims, problems, where)
            if sp.simplify(da) != 1:
                problems.append(f"ARGUMENT of {e.func.__name__}( {arg} ) has dimension [{show(da)}]; it must be dimensionless")
        if e.func in (sp.Abs, sp.re, sp.im, sp.conjugate, sp.sign) and e.args:
            return dim(e.args[0], dims, [], where)
        if e.func == sp.sqrt:
            return dim(e.args[0], dims, [], where) ** sp.Rational(1, 2)
        return sp.Integer(1)
    if isinstance(e, sp.Derivative):
        out = dim(e.expr, dims, problems, where)
        for v, n in e.variable_count:
            out /= dim(v, dims, problems, where) ** n
        return out
    if isinstance(e, sp.Integral):
        out = dim(e.function, dims, problems, where)
        for lim in e.limits:
            out *= dim(lim[0], dims, problems, where)
        return out
    problems.append(f"don't know how to take the dimension of {e} ({type(e).__name__}); treated as dimensionless")
    return sp.Integer(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("formula")
    ap.add_argument("--dim", nargs="*", default=[], help="symbol=M*L/T**2 ...")
    a = ap.parse_args()
    dims = {}
    for spec in a.dim:
        n, _, d = spec.partition("=")
        dims[n.strip()] = sp.sympify(d, locals=BASE)
    loc = {n: sp.Symbol(n) for n in list(dims) + list(CONST) }
    problems = []
    if "=" in a.formula and "==" not in a.formula:
        lhs, rhs = a.formula.split("=", 1)
        Le, Re = sp.sympify(lhs, locals=loc), sp.sympify(rhs, locals=loc)
        dl, dr = dim(Le, dims, problems, "LHS"), dim(Re, dims, problems, "RHS")
        print(f"LHS [{show(dl)}]\nRHS [{show(dr)}]")
        if sp.simplify(dl / dr) != 1:
            problems.append(f"SIDES DISAGREE: LHS/RHS has dimension [{show(dl / dr)}]  <- this is exactly what is missing "
                            "on the RHS (or extra on the LHS)")
    else:
        e = sp.sympify(a.formula, locals=loc)
        print(f"dimension: [{show(dim(e, dims, problems))}]")
    if problems:
        print(f"VERDICT: {len(problems)} problem(s):")
        for p in problems:
            print("  - " + p)
        return 1
    print("VERDICT: dimensionally consistent (necessary, not sufficient: also check limits and symmetries).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
