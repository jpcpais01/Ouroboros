# ARCHITECT T013: exact certificate for Tsygvintsev's inequality  (dDelta/dt)^2 >= 4 Delta Delta_2  at L = 0,
# for all positive masses.  Relative coordinates u = q1-q0, v = q2-q0, a = u', b = v'.
#   D  = u ^ v,  D1 = a ^ v + u ^ b (= dD/dt),  D2 = a ^ b  (velocity area)
#   Lr = sum_{i<j} m_i m_j (q_i-q_j)^(v_i-v_j) = M * (angular momentum about the centre of mass)
# g = M * (mass metric on (u,v));  S = X g X^T (inertia tensor * M),  Mm = X' g X^T.
import sympy as sp
m0,m1,m2,u1,u2,v1,v2,a1,a2,b1,b2 = sp.symbols('m0 m1 m2 u1 u2 v1 v2 a1 a2 b1 b2')
p,q,r,s,t,w = sp.symbols('p q r s t w')
M = m0+m1+m2
g = sp.Matrix([[m1*(m0+m2), -m1*m2],[-m1*m2, m2*(m0+m1)]])
G = lambda X,Y: (sp.Matrix([X])*g*sp.Matrix([Y]).T)[0]
X1,X2,Y1,Y2 = (u1,v1),(u2,v2),(a1,b1),(a2,b2)
S11,S22,S12 = G(X1,X1),G(X2,X2),G(X1,X2)
M11,M22,M12,M21 = G(Y1,X1),G(Y2,X2),G(Y1,X2),G(Y2,X1)
Lr = m0*m1*(u1*a2-u2*a1)+m0*m2*(v1*b2-v2*b1)+m1*m2*((v1-u1)*(b2-a2)-(v2-u2)*(b1-a1))
D = u1*v2-u2*v1; D1 = a1*v2-a2*v1+u1*b2-u2*b1; D2 = a1*b2-a2*b1
P0 = m0*m1*m2*M
print('(0)  Lr = M21 - M12                         :', sp.expand(Lr-(M21-M12))==0)
print('(0)  det g = m0 m1 m2 M                     :', sp.expand(g.det()-P0)==0)
print('(0)  S11 = sum of squares                   :', sp.expand(S11-(m0*m1*u1**2+m0*m2*v1**2+m1*m2*(v1-u1)**2))==0)
print('(i)  det S = D^2 det g                      :', sp.expand(S11*S22-S12**2-D**2*P0)==0)
lhs = D**2*P0**2*(D1**2-4*D*D2)
rhs = (M11*S22-(M12+M21)*S12+M22*S11)**2-4*(M11*M22-M12*M21)*(S11*S22-S12**2)
print('(ii) D^2 detg^2 (D1^2-4 D D2) = tr(M adj S)^2 - 4 det M det S (any L):', sp.expand(lhs-rhs)==0)
E = (p*w-2*q*t+r*s)**2-4*(p*r-q**2)*(s*w-t**2)
cert = (s*(r*s-p*w)+2*t*(p*t-q*s))**2+4*(s*w-t**2)*(p*t-q*s)**2
print('(iii) s^2 E = square + 4 det S * square     :', sp.expand(s**2*E-cert)==0)
# general L:  D1^2 - 4 D D2 >= -Lr^2/(det g)
Esym = E.subs({p:M11,r:M22,q:(M12+M21)/2,s:S11,w:S22,t:S12})
print('(iv) any L: D^2 detg^2 (D1^2-4 D D2) = E_sym - Lr^2 D^2 detg :', sp.expand(lhs-(Esym-Lr**2*D**2*P0))==0)
# weighted power mean certificate
c1,c2,c3,y1,y2,y3 = sp.symbols('c1 c2 c3 y1 y2 y3')
C = c1+c2+c3; Sy = c1*y1+c2*y2+c3*y3
pm = C**3*(c1*y1**3+c2*y2**3+c3*y3**3)-C*Sy**3 - sum(c*(C*y-Sy)**2*(C*y+2*Sy) for c,y in ((c1,y1),(c2,y2),(c3,y3)))
print('(v)  C^3 sum c y^3 - C (sum c y)^3 = sum c (C y - S)^2 (C y + 2 S):', sp.expand(pm)==0)
