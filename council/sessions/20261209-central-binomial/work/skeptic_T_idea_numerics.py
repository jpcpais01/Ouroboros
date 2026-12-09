# SKEPTIC opening round: high-precision S_k and suspicion tests (memory-suspected forms are CONJECTURES)
from mpmath import mp, mpf, binomial, nsum, inf, pi, sqrt, zeta, clsin, psi, pslq, identify, asin, log
mp.dps = 80
def S(k):
    # direct summation with ratio recursion; terms decay like 4^-n, 300 terms give >150 digits
    t = mpf(1)/2; s = mpf(0)  # 1/binom(2,1)
    for n in range(1, 400):
        s += t / mpf(n)**k
        t = t * (n+1) / (2*(2*n+1))   # 1/C(2n+2,n+1) = 1/C(2n,n) * (n+1)/(2(2n+1))
    return s
Sv = {k: S(k) for k in range(0, 7)}
for k in Sv: print(k, mp.nstr(Sv[k], 50))
C2 = clsin(2, pi/3)  # Clausen Cl_2(pi/3)
print("Cl2(pi/3)", mp.nstr(C2, 30))
# suspected (memory) forms -- to be tested, not trusted
print("S0 - (1/3+2pi sqrt3/27)", Sv[0] - (mpf(1)/3 + 2*pi*sqrt(3)/27))
print("S1 - pi sqrt3/9", Sv[1] - pi*sqrt(3)/9)
print("S2 - pi^2/18", Sv[2] - pi**2/18)
print("S4 - 17pi^4/3240", Sv[4] - 17*pi**4/3240)
# S3: PSLQ over a small, honest basis
basis = [Sv[3], zeta(3), pi*C2, pi**3*sqrt(3), pi**2*log(3), pi**3]
print("S3 pslq", pslq(basis, maxcoeff=10**6, maxsteps=10**6))
basis = [Sv[3], zeta(3), pi*C2]
print("S3 pslq small", pslq(basis, maxcoeff=10**6, maxsteps=10**6))
# S4 with a richer basis: does pi^4 alone survive?
basis = [Sv[4], pi**4, zeta(3)*pi*sqrt(3), C2**2, pi*sqrt(3)*clsin(4,pi/3)/pi*pi]
print("S4 pslq", pslq(basis, maxcoeff=10**6, maxsteps=10**6))
# S5: try the naive basis; expect failure (warning sign for spurious hits)
basis = [Sv[5], zeta(5), pi**2*zeta(3), pi*clsin(4,pi/3), pi**3*C2]
print("S5 pslq naive", pslq(basis, maxcoeff=10**5, maxsteps=10**6))
# generating function check: sum (2x)^{2n}/(n^2 C(2n,n)) = 2 asin(x)^2 at x=0.3
x = mpf('0.3'); g = nsum(lambda n: (2*x)**(2*n)/(n**2*binomial(2*n,n)), [1, inf])
print("gf residual", g - 2*asin(x)**2)
