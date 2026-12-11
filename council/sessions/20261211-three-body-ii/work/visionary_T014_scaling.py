"""VISIONARY T014: the umbilic scaling laws across the force exponent, from the five share-plane grids."""
import numpy as np, re
rows = []
for tag in ("a09932", "a09949", "a09983", "newton", "a10034"):
    s = open("visionary_T014_analyse_%s.out" % tag).read()
    m = re.search(r"SUMMARY alpha=(\S+) A=(\S+) B=(\S+) nu1=(\S+) inradius=(\S+) cuspratio=(\S+) c4=(\S+)", s)
    rows.append([float(v) for v in m.groups()])
    r = re.search(r"ratio over the \d+ grid points.*min (\S+)\s+max (\S+)", s); rows[-1] += [float(r.group(1))]
R = np.array(rows); al, A, B, nu, ef, cr, c4, rmin = R.T
p = np.polyfit(al, A, 2); roots = np.roots(p); astar = roots[np.argmin(abs(roots-0.9966))].real
dA = np.polyval(np.polyder(p), astar); Bs = np.interp(astar, al, B)
print("A(alpha) quadratic fit: zero at alpha* = %.6f,  A'(alpha*) = %.4f,  B(alpha*) = %.4f,  c4 = %.3f" % (astar, dA, Bs, np.interp(astar, al, c4)))
print("leading-order laws:  eps_f = 3 A^2/(4B) ~ %.4f (alpha-alpha*)^2,   nu_1 ~ %.4f |alpha-alpha*|" % (3*dA**2/(4*Bs), np.mean(nu/abs(al-astar))))
print("\n alpha     alpha-alpha*    A          B       kappa=c4c2/c3^2  eps_f (inradius)  eps_f/(alpha-alpha*)^2  3A^2/4B     cusp/fold   3-cusp/fold   nu_1       nu_1/|alpha-alpha*|  min Hessian-law ratio")
for a_, A_, B_, n_, e_, c_, c4_, r_ in R:
    d = a_ - astar; kap = c4_*(3*A_/4)/(B_/4)**2
    print(" %.4f   %+.6f   %+.6f  %.4f   %+.5f      %.6e      %.4f              %.6e  %.6f   %+.1e    %.8f   %.4f            %.5f" % (a_, d, A_, B_, kap, abs(e_), abs(e_)/d**2, 3*A_**2/(4*B_), c_, 3-c_, n_, n_/abs(d), r_))
print("\nNewton (alpha = 1): eps_f(1)/eps_f(0.9983) = %.4f  [(d1/d2)^2 = %.4f];  eps_f(1.0034)/eps_f(1) = %.4f  [(d1/d2)^2 = %.4f]"
      % (ef[3]/ef[2], ((1-astar)/(0.9983-astar))**2, ef[4]/ef[3], ((1.0034-astar)/(1-astar))**2))
