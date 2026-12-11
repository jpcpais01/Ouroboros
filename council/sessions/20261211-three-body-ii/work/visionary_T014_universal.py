"""VISIONARY T014: the three universal numbers of the umbilic (3, 2/3, -3) are exact to FIRST order in the quartic
correction: Phi = c2 |w|^2 + c3 Re w^3 + c4 |w|^4, expanded in c4 (sympy).  w = x + i (2/sqrt3) y."""
import sympy as sp
x, y, c2, c3, c4, e = sp.symbols('x y c2 c3 c4 e', real=True)
r2 = x**2 + sp.Rational(4, 3)*y**2
Phi = c2*r2 + c3*(x**3 - 4*x*y**2) + e*c4*r2**2
xi = -sp.diff(Phi, x)
def ser(expr): return sp.simplify(sp.series(expr, e, 0, 2).removeO())
def root(eq, x0):
    """root of eq(x) = 0 near x0, to first order in e"""
    x1 = sp.symbols('x1'); s = sp.solve(sp.diff(eq.subs(x, x0 + e*x1), e).subs(e, 0), x1)[0]; return x0 + e*s
P0 = Phi.subs(y, 0); X0 = xi.subs(y, 0)
xf = root(sp.diff(P0, x, 2), -c2/(3*c3)); xif = ser(X0.subs(x, xf))                     # fold of the symmetric branch
xc = root(sp.diff(Phi, y, 2).subs(y, 0), c2/(3*c3)); xic = ser(X0.subs(x, xc))          # cusp (pitchfork)
xs = root(sp.cancel(X0/x), -2*c2/(3*c3)); D = ser(P0.subs(x, xs))                       # Simo's eight at equal masses
print("fold  xi_f =", sp.factor(xif)); print("cusp  xi_c =", sp.factor(xic))
print("cusp/fold  =", sp.simplify(sp.series(xic/xif, e, 0, 2).removeO()), "  (exactly -3 to first order)")
print("excess D   =", sp.factor(D))
print("D / (xi_f * |x_S|) =", sp.simplify(sp.series(D/(xif*(-xs)), e, 0, 2).removeO()), "  (Archimedes 2/3 to first order)")
H = sp.diff(Phi, x, 2)*sp.diff(Phi, y, 2) - sp.diff(Phi, x, y)**2
print("det Hess(Simo)/det Hess(Moore) =", sp.simplify(sp.series(H.subs({y: 0, x: xs})/H.subs({x: 0, y: 0}), e, 0, 2).removeO()), "  (first-order term in kappa = c4 c2/c3^2)")
