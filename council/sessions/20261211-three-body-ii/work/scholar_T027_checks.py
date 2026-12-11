"""SCHOLAR T027 checks (arithmetic only; no literature is fetched here).
1. Kapela-Simo 2007 (Nonlinearity 20, 1241), Table 4: rigorous intervals for T1, T2 (traces of the two planar
   elliptic pairs of the eight, period 2*pi normalisation irrelevant for traces) against VISIONARY T023 a, b.
2. Morse form of the tumbling theorem: the identity
      (1/b_j - 1/b_i)(1/b_k - 1/b_i) = (b_i-b_j)(b_i-b_k) / (b_i^2 b_j b_k)
   and the sign rule  sign Delta_i = (-1)^{m_i} sign(b_j b_k),  m_i = #{j : 1/b_j < 1/b_i},
   on the eight and on I.B_1 (tensors from T023 / T021), plus 20000 random triples.
"""
from fractions import Fraction as F
import random, sympy as sp

# 1 ---------------------------------------------------------------------------------------------
T1 = (F('1.997195667'), F('1.997204261'))       # printed as 1.997^{204261}_{195667}
T2 = (F('-0.595197631'), F('-0.595189038'))     # printed as -0.5951^{89038}_{97631}
a = F('1.997199964184076777030498755'); b = F('-0.595193335037425897369939443')
print("1. a in KS interval:", T1[0] < a < T1[1], "  b in KS interval:", T2[0] < b < T2[1])
print("   a/2 =", float(a/2), " (KS/Simo real part 0.99859998);  b/2 =", float(b/2), " (-0.29759667)")
print("   KS half-widths:", float((T1[1]-T1[0])/2), float((T2[1]-T2[0])/2), " VISIONARY: 4e-28, 5e-28")

# 2 ---------------------------------------------------------------------------------------------
bi, bj, bk = sp.symbols('b_i b_j b_k', nonzero=True)
lhs = (1/bj - 1/bi)*(1/bk - 1/bi); rhs = (bi-bj)*(bi-bk)/(bi**2*bj*bk)
print("2. identity residual (sympy):", sp.simplify(lhs-rhs))

def table(name, B):
    print("  ", name)
    for i,(ax,b_) in enumerate(B):
        others = [B[j][1] for j in range(3) if j != i]
        m = sum(1 for o in others if 1/o < 1/b_)
        delta = (b_-others[0])*(b_-others[1])            # HERETIC (e): 2-(lam+1/lam) = delta*eps^2
        rule = (-1)**m * (1 if others[0]*others[1] > 0 else -1)
        print(f"     axis {ax:7s} b*={b_:+9.4f} 1/b*={1/b_:+8.4f}  m_i={m}  (b_i-b_j)(b_i-b_k)={delta:+9.3f}"
              f"  -> {'elliptic' if delta>0 else 'HYPERBOLIC'};  rule sign={rule:+d}  agree={ (delta>0)==(rule>0) }")
table("eight (T023 enclosure)", [("long",-3.93485153),("short",1.46001278),("normal",-14.36405131)])
table("I.B_1 (T021)", [("b=-4.03",-4.033476),("b=-2.11",-2.112169),("normal",11.829359)])
random.seed(1); bad = 0
for _ in range(20000):
    v = [random.uniform(-5,5) for _ in range(3)]
    if min(abs(x) for x in v) < 1e-3 or min(abs(v[0]-v[1]),abs(v[0]-v[2]),abs(v[1]-v[2])) < 1e-3: continue
    for i in range(3):
        o = [v[j] for j in range(3) if j != i]
        m = sum(1 for x in o if 1/x < 1/v[i])
        if ((v[i]-o[0])*(v[i]-o[1]) > 0) != ((-1)**m*(o[0]*o[1]) > 0): bad += 1
print("   random triples: failures of the sign rule =", bad)
print("   number of saddles of 1/b on the sphere per triple is always 1; of b: always 1; they coincide iff all b_i have one sign")
