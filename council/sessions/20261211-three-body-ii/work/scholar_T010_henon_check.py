# SCHOLAR T010. (1) Henon's relation dT/dA = -dPhi/dE (Celest. Mech. 15 (1977) 99) in scale-invariant variables
#               is the council's first law dT* = (1/2) L* dtheta.   (2) Kapela-Simo torsion vs CRAFTSMAN's Law B fit.
import sympy as sp
E, A, p = sp.symbols('E A p', real=True)   # E<0; test with a generic family: T*(x) arbitrary, Phi determined by the first law
x = A*sp.sqrt(-E)                             # L* = A|E|^(1/2)
c = sp.symbols('c0:6')
Tstar = lambda z: sum(c[k]*z**k for k in range(6))            # arbitrary polynomial T*(L*)
# first law: dT* = (1/2) L* dPhi  =>  Phi'(z) = 2 T*'(z)/z  (take c1 = 0 so that Phi is regular at L*=0)
z = sp.symbols('z')
Phi_of = sp.integrate(sp.simplify(2*sp.diff(Tstar(z).subs(c[1],0), z)/z), z)
T = Tstar(x).subs(c[1],0)*(-E)**sp.Rational(-3,2)
Phi = Phi_of.subs(z, x)
print("Henon residual dT/dA + dPhi/dE for a family obeying the first law:", sp.simplify(sp.diff(T, A) + sp.diff(Phi, E)))
# and the converse: perturb Phi' away from the first law and the relation fails
Phi_bad = Phi + x**2
print("same residual when Phi is changed by L*^2 (first law violated):   ", sp.simplify(sp.diff(T, A) + sp.diff(Phi_bad, E)))
import math

# (2) Kapela-Simo (arXiv:1105.3235, sec. 5.2): h=-1.2929708570, d11=-37.610, d12=d21=3.5110, d22=0.0821, det=-15.3732
import math
h = 1.2929708570; d11 = -37.610; T8 = 9.2376827508   # T8 = T*_8 as used by CRAFTSMAN (T002)
tau11 = 2*math.pi*d11/math.sqrt(h)
print("tau_11 = 2 pi d11 / sqrt|h| = %.3f   (CRAFTSMAN's prediction from the satellite fit: |tau_11| ~ 208)" % tau11)
a_pred = math.pi*math.sqrt(h)/(2*T8*abs(d11))
print("|a| predicted from Kapela-Simo d11: pi sqrt|h| / (2 T8 |d11|) = %.6f   (CRAFTSMAN's fitted a = 0.005138)" % a_pred)
print("ratio fitted/predicted = %.5f" % (0.005138/a_pred))
# the eight's period at h: T = T8/|h|^1.5 should be ~ 2 pi (they say 'close to 2 pi')
print("T at this h = %.6f (2 pi = %.6f)" % (T8/h**1.5, 2*math.pi))
