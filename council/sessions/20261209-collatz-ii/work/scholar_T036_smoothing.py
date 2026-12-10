# Scholar T036: Durrett-Liggett/Guivarc'h/Liu conditions for the two Collatz smoothing transforms
from mpmath import mp, mpf, log, diff, findroot, nsum, inf
mp.dps=30
# (I) Lagarias-Weiss-type BRW for w(y)=y d(B(y)):  W = 1/2 W_1 + 1[y=2 mod 3] 3/2 W_2
m1=lambda s: mpf(1)/2**s + mpf(1)/3*(mpf(3)/2)**s
# (II) 3-adic Syracuse cascade: weights 3*2^-a, each admissible w.p. 1/3
m2=lambda s: nsum(lambda a: mpf(1)/3*(3*mpf(2)**-a)**s, [1,inf])
F=lambda q: mpf(3)**(q-1)/(2**q-1)
for name,m in (("LW",m1),("3adic",m2)):
    print(name,"m(1)=",m(1),"m(2)=",m(2),"m'(1)=",diff(m,1),"m'(2)=",diff(m,2),
          "root in (1.5,3):",findroot(lambda s:m(s)-1,2.3))
print("F(q)==m2(q) at q=2.7:",F(mpf(2.7)),m2(mpf(2.7)))
# Shmerkin similarity L^q dimension for mu = sum 2^-a (phi_a)_* mu, ratio 1/3: dim_S(q)=log_3(2^q-1)/(q-1)
for q in (1.5,2,2.5,3,4):
    q=mpf(q); print("q=",q," dim_S=",log(2**q-1,3)/(q-1))
# lattice check: log(1/2)/log(3/2) irrational (not rational with small denom)
print("log2/log1.5 =",log(2)/log(mpf(3)/2))
