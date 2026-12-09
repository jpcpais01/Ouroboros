# CRAFTSMAN T002: high-precision values of S_k, gen. function checks, PSLQ searches.
from mpmath import mp, mpf, binomial, nsum, inf, pi, sqrt, zeta, asin, clsin, polylog, pslq, quad, cot, log, sin, identify, psi
mp.dps = 80
def S(k):
    # term ratio: t_{n+1}/t_n = (n/(n+1))^k * (n+1)/(2(2n+1)); sum directly (converges like 4^-n)
    s = mpf(0); t = mpf(1)/2  # n=1 term for k: 1/(1^k * 2)
    n = 1
    while True:
        s += t
        tn = t * (mpf(n)/(n+1))**k * (n+1) / (2*(2*n+1))
        n += 1
        if abs(tn) < mpf(10)**(-mp.dps-5): break
        t = tn
    return s
vals = {k: S(k) for k in range(0,7)}
for k,v in vals.items(): print("S_%d ="%k, mp.nstr(v,60))
r3 = sqrt(3)
print("\n-- conjectured closed forms (S_0,S_1,S_2: derived below; S_3,S_4 suspected) --")
cands = {
 0: mpf(1)/3 + 2*pi*r3/27,
 1: pi*r3/9,
 2: pi**2/18,
 4: 17*pi**4/3240,
}
for k,c in cands.items(): print(k, mp.nstr(vals[k]-c, 5))
# generating function: sum x^{2n}/(n^2 C(2n,n)) = 2 asin(x/2)^2 at x=1.3
x = mpf('1.3')
g = nsum(lambda n: x**(2*n)/(n**2*binomial(2*n,n)), [1,inf])
print("\ngenfun check 2asin(x/2)^2 at x=1.3:", mp.nstr(g-2*asin(x/2)**2,5))
# integral reps: S_3 = 4 int_0^{pi/6} phi^2 cot(phi) dphi
I3 = 4*quad(lambda p: p**2*cot(p), [0, pi/6])
print("S_3 - 4 int phi^2 cot phi:", mp.nstr(vals[3]-I3,5))
# PSLQ for S_3 over {zeta3, pi*Cl2(pi/3), pi^3*sqrt3, pi*sqrt3*log3}
Cl2 = clsin(2, pi/3)
basis = [vals[3], zeta(3), pi*Cl2, pi**3*r3, pi*r3*log(3)]
print("PSLQ S_3:", pslq(basis, maxcoeff=10**6, maxsteps=10**6))
# PSLQ for S_4 over {pi^4, zeta3*pi*sqrt3?, Cl2^2, pi*Cl3?}
basis4 = [vals[4], pi**4, pi**2*Cl2**2/pi**2*1, zeta(3)*pi*r3, pi*r3*clsin(3,pi/3)]
print("PSLQ S_4:", pslq(basis4, maxcoeff=10**6, maxsteps=10**6))
