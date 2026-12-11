"""CRAFTSMAN T012 (a): symbolic audit of the syzygy-clock theorem (SCHOLAR T006 Thm B, SKEPTIC T007 Thm S, HERETIC T008 A0-A2).
Exact SymPy identities in relative coordinates u=q1-q0, v=q2-q0 (centre of mass at rest), all masses, ANY angular momentum."""
import sympy as sp, random, mpmath as mp
m0, m1, m2 = sp.symbols('m0 m1 m2', positive=True)
u1, u2, v1, v2, du1, du2, dv1, dv2 = sp.symbols('u1 u2 v1 v2 du1 du2 dv1 dv2', real=True)
r01, r02, r12 = sp.symbols('r01 r02 r12', positive=True)
M = m0+m1+m2; P = m0*m1*m2
wed = lambda a, b: a[0]*b[1]-a[1]*b[0]; dot = lambda a, b: a[0]*b[0]+a[1]*b[1]
u = (u1, u2); v = (v1, v2); du = (du1, du2); dv = (dv1, dv2)
w = (v1-u1, v2-u2); dw = (dv1-du1, dv2-du2)            # r_12 = q2-q1
I = (m0*m1*dot(u, u)+m0*m2*dot(v, v)+m1*m2*dot(w, w))/M
K = (m0*m1*dot(du, du)+m0*m2*dot(dv, dv)+m1*m2*dot(dw, dw))/(2*M)
L = (m0*m1*wed(u, du)+m0*m2*wed(v, dv)+m1*m2*wed(w, dw))/M
Dl = wed(u, v); dI = 2*(m0*m1*dot(u, du)+m0*m2*dot(v, dv)+m1*m2*dot(w, dw))/M; dD = wed(du, v)+wed(u, dv)
ddu = tuple(-(m0+m1)*u[k]/r01**3 + m2*(w[k]/r12**3 - v[k]/r02**3) for k in range(2))
ddv = tuple(-(m0+m2)*v[k]/r02**3 - m1*(w[k]/r12**3 + u[k]/r01**3) for k in range(2))
Q = (m0+m1)/r01**3+(m0+m2)/r02**3+(m1+m2)/r12**3
U = m0*m1/r01+m0*m2/r02+m1*m2/r12
print("== (A0) any L, any masses:  Delta'' = -Q Delta + 2 du^dv        residual:", sp.simplify(wed(ddu, v)+2*wed(du, dv)+wed(u, ddv)-(-Q*Dl+2*wed(du, dv))))
print("== (KIN) the kinematic identity, with its exact L-term (polynomial identity in 8 variables and 3 masses):")
W = dot(du, v)-dot(u, dv)
res = sp.simplify(sp.together(2*I*wed(du, dv)-dI*dD+4*K*Dl-2*L*W))
print("   2 I (du^dv) - I' Delta' + 4 K Delta - 2 L (du.v - u.dv)  =", res)
print("   hence, ANY L:   Delta'' - (I'/I) Delta' + (Q + 4K/I) Delta = (2L/I) (du.v - u.dv)")
print("== (PYTH) shape-sphere Pythagoras: with Z = 2 L Delta - I (du.v - u.dv),")
Z = 2*L*Dl-I*W
res2 = sp.simplify(sp.together((I*dD-dI*Dl)**2+Z**2-(M/P)*(2*K*I-dI**2/4-L**2)*(I**2-4*P*Dl**2/M)))
print("   (I D' - I' D)^2 + Z^2 - (M/P)(2IK - I'^2/4 - L^2)(I^2 - 4 P D^2/M) =", res2)
print("   [2IK - I'^2/4 - L^2 = 2 I K_shape >= 0 is Sundman; I^2 >= 4 P D^2/M with equality at Lagrange's triangle]")
print("== (LIOUVILLE) y = Delta/sqrt(I):  y'' = -Omega0^2 y + 2 L (du.v-u.dv)/I^(3/2),  Omega0^2 = Q - U/I + 6(K - I'^2/(8I))/I")
mp.mp.dps = 40; random.seed(5); worst = 0; worstL = 0
sy = (u1, u2, v1, v2, du1, du2, dv1, dv2, m0, m1, m2)
fI, fK, fL, fD, fdI, fdD, fW = [sp.lambdify(sy, e, 'mpmath') for e in (I, K, L, Dl, dI, dD, W)]
for trial in range(2000):
    a = [mp.mpf(random.uniform(-2, 2)) for _ in range(8)]+[mp.mpf(random.uniform(0.05, 3)) for _ in range(3)]
    uu, vv = a[0:2], a[2:4]; ww = [vv[0]-uu[0], vv[1]-uu[1]]
    R01, R02, R12 = [mp.sqrt(t[0]**2+t[1]**2) for t in (uu, vv, ww)]
    Iv, Kv, Lv, Dv, dIv, dDv, Wv = [f(*a) for f in (fI, fK, fL, fD, fdI, fdD, fW)]
    Qv = (a[8]+a[9])/R01**3+(a[8]+a[10])/R02**3+(a[9]+a[10])/R12**3; Uv = a[8]*a[9]/R01+a[8]*a[10]/R02+a[9]*a[10]/R12
    ddDv = -Qv*Dv+2*(a[4]*a[7]-a[5]*a[6]); ddIv = 4*Kv-2*Uv
    ydd = ddDv/mp.sqrt(Iv)-dDv*dIv/Iv**1.5-Dv*ddIv/(2*Iv**1.5)+3*Dv*dIv**2/(4*Iv**2.5)
    Om = Qv-Uv/Iv+6*(Kv-dIv**2/(8*Iv))/Iv
    pred = -Om*Dv/mp.sqrt(Iv)+2*Lv*Wv/Iv**1.5
    worst = max(worst, abs(ydd-pred)/(abs(ydd)+1)); worstL = max(worstL, abs(Lv))
print("   2000 random states, random masses in [0.05,3], L up to %.1f: max relative |y'' - prediction| = %s" % (worstL, mp.nstr(worst, 3)))
print("== (S2) all masses:  M(QI - U) = P*sum(1/r) + P*sum_{k!=l} (m_n/m_l) r_l^2/r_k^3 + P*[(sum r^2)(sum r^-3) - 3 sum 1/r]   (n = third index)")
a, b, c = sp.symbols('a b c', positive=True)   # a=r12 (opposite body 0), b=r02, c=r01
ms = [m0, m1, m2]; rs = [a, b, c]
Ir = (m1*m2*a**2+m0*m2*b**2+m0*m1*c**2)/M; Qr = (m1+m2)/a**3+(m0+m2)/b**3+(m0+m1)/c**3; Ur = m1*m2/a+m0*m2/b+m0*m1/c
S1 = sum(1/r for r in rs)
extra = P*sum((ms[3-k-l]/ms[l])*rs[l]**2/rs[k]**3 for k in range(3) for l in range(3) if k != l)
cheb = sum(r**2 for r in rs)*sum(r**-3 for r in rs)-3*S1
print("   residual:", sp.simplify(M*(Qr*Ir-Ur)-P*S1-extra-P*cheb))
print("   Chebyshev term = sum_{i<j} (r_i^2-r_j^2)(r_j^-3-r_i^-3):  residual",
      sp.simplify(cheb-sum((rs[i]**2-rs[j]**2)*(rs[j]**-3-rs[i]**-3) for i in range(3) for j in range(i+1, 3))))
x, y_, z = sp.symbols('x y z', positive=True)
print("== power mean, x=1/r_k: 9(x^3+y^3+z^3) >= (x+y+z)^3")
# Schur-type certificate: 9 sum x^3 - (sum x)^3 = 8 sum x^3 - 3 sum_{sym} x^2 y - 6xyz
print("   certificate: 9 S3 - S1^3 = 3[(x+y)(x-y)^2+(x+z)(x-z)^2+(y+z)(y-z)^2] + 2[x^3+y^3+z^3-3xyz]; residual:",
      sp.expand(9*(x**3+y_**3+z**3)-(x+y_+z)**3-3*((x+y_)*(x-y_)**2+(x+z)*(x-z)**2+(y_+z)*(y_-z)**2)-2*(x**3+y_**3+z**3-3*x*y_*z)))
print("== equal masses m: Q I - 2 U = (2 m^2/3) * Chebyshev term >= 0, and Q/2 = m sum r^-3 >= (m/9)(sum 1/r)^3 = U^3/(9 m^5): Omega^2 >= U^3/(9 m^5)")
mm = sp.symbols('m', positive=True); sub = {m0: mm, m1: mm, m2: mm}
print("   residual of QI-2U:", sp.simplify((Qr*Ir-2*Ur).subs(sub)-sp.Rational(2, 3)*mm**2*cheb))
