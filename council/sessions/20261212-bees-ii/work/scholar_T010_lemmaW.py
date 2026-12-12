# Numerical check of "Lemma W" for the two-type Poisson process (haplodiploid forward descendants).
# f_F(x)=exp(xF-1+r(xM-1)), f_M(x)=exp((xF-1)/r).  Chernoff: P(1<=|Y_s|<=b) <= e^{lam b}[f^s(e^{-lam}1)-f^s(0)], lam=1/b.
# Compare to rho^s b^kappa, rho=Perron(J(q)), kappa=ln(1/rho)/ln(phi).
import numpy as np, sys
from mpmath import mp, mpf, exp, log, matrix, findroot, eig, sqrt
mp.dps=40
r=mpf(sys.argv[1]) if len(sys.argv)>1 else mpf(1)
f=lambda x:(exp(x[0]-1+r*(x[1]-1)),exp((x[0]-1)/r))
q=[mpf(0),mpf(0)]
for _ in range(4000): q=f(q)
J=matrix([[q[0],r*q[0]],[q[1]/r,0]])   # df_i/dx_j at q (f_i * derivative of exponent)
ev=eig(J)[0]; rho=max(abs(e) for e in ev)
phi=(1+sqrt(5))/2; kappa=log(1/rho)/log(phi)
print("r",r,"q",q,"rho",rho,"kappa",kappa)
def it(x,s):
    for _ in range(s): x=f(x)
    return x
for b in [10,100,1000,10**4,10**6]:
    lam=mpf(1)/b
    row=[]
    for s in [10,20,30,40,60,80]:
        # type F start
        hi=it([exp(-lam)]*2,s)[0]; lo=it([mpf(0)]*2,s)[0]
        B=exp(lam*b)*(hi-lo)
        row.append(float(B/(rho**s*mpf(b)**kappa)))
    print("b=%g ratio B/(rho^s b^kappa) at s=10,20,30,40,60,80:"%b,["%.3g"%v for v in row])
