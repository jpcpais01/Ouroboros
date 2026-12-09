# ARCHITECT T002: check the "master lemma" S_{k+2} = (-2)^k/k! * int_0^{pi/3} t*L(t)^k dt,  L(t)=log(2 sin(t/2))
# plus theta-parametrized formulas for S_0, S_1, S_2 and the derived S_3, the conjectured S_4.
from mpmath import mp, mpf, binomial, nsum, inf, quad, log, sin, tan, cos, pi, sqrt, zeta, clsin, clcos, factorial
mp.dps = 60
def S(k): return nsum(lambda n: 1/(n**k*binomial(2*n,n)), [1,inf])
L = lambda t: log(2*sin(t/2))
def master(k):  # S_{k+2}
    return (-2)**k/factorial(k)*quad(lambda t: t*L(t)**k, [0, pi/3])
def dig(a,b): return -mp.log10(abs(a-b)/abs(a)) if a!=b else mp.dps
for k in range(0,5):
    print("S_%d via master lemma: %.1f digits" % (k+2, dig(S(k+2), master(k))))
th = pi/3
cands = {0: 1/mpf(3)+2*pi*sqrt(3)/27, 1: pi*sqrt(3)/9, 2: pi**2/18,
         3: 2*pi/3*clsin(2,pi/3) - mpf(4)/3*zeta(3), 4: 17*pi**4/3240}
for k,v in cands.items(): print("S_%d closed form: %.1f digits" % (k, dig(S(k), v)))
print("Cl_3(pi/3) = zeta(3)/3 :", dig(clcos(3,pi/3), zeta(3)/3))
print("S_5 =", S(5))
