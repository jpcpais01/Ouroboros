# INTUITIONIST: PSLQ probe of S_6 against a small weight-6 hexagonal basis (exploratory, not a claim)
from mpmath import *
mp.dps = 80
S6 = nsum(lambda n: 1/(n**6*binomial(2*n,n)), [1, inf])
L = lambda th: log(2*sin(th/2))
ls6 = quad(lambda th: L(th)**5, [0, pi/6, pi/3])     # Ls_6(pi/3) up to sign
C2 = clsin(2, pi/3); C6 = clsin(6, pi/3)               # sin-type Clausen (irreducible at even order)
basis = [S6, pi**6, zeta(3)**2, C6*1, pi*zeta(5), pi*zeta(3)*C2, pi**2*C2**2, ls6]
print("with Ls6:", pslq(basis, maxcoeff=10**6, maxsteps=10**6))
print("without Ls6:", pslq(basis[:-1], maxcoeff=10**6, maxsteps=10**6))
