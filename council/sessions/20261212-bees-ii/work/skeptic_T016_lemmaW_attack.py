# Skeptic T016: attack steps 2-3 of Scholar's Lemma W (work/scholar_T010_lemmaW.py).
# (A) step 2: expansion phase y_{n+1}=1-exp(-L y_n): check the one-step growth inequality, exit time u(b), componentwise floor.
# (B) step 3 + final bound: ratio B(s,b)/(rho^s b^kappa) for extreme r, both founder types, dense b (log-periodicity), all s>=1.
from mpmath import mp, mpf, exp, expm1, log, sqrt, matrix, eig
import sys
mp.dps=80
phi=(1+sqrt(5))/2
def setup(r):
    f=lambda x:(exp(x[0]-1+r*(x[1]-1)),exp((x[0]-1)/r))
    q=[mpf(0),mpf(0)]
    for _ in range(6000): q=f(q)
    J=matrix([[q[0],r*q[0]],[q[1]/r,0]])
    rho=max(abs(e) for e in eig(J)[0])
    kappa=log(1/rho)/log(phi)
    return f,q,rho,kappa
def it(f,x,s):
    for _ in range(s): x=f(x)
    return x
print("=== (A) step 2: expansion phase")
for r in [mpf('0.05'),mpf(1),mpf(20)]:
    f,q,rho,kappa=setup(r)
    h=(mpf(1), r/phi)                       # left Perron vector of L=[[1,r],[1/r,0]]
    L=lambda y:(y[0]+r*y[1], y[0]/r)
    worst=mpf(10)
    for b in [mpf(10)**k for k in (1,3,6,12,24)]:
        y=[-expm1(-1/b)]*2; n=0; dprime=mpf('0.05')
        minratio=mpf(10)
        while h[0]*y[0]+h[1]*y[1] < dprime:
            Ly=L(y); hy=h[0]*y[0]+h[1]*y[1]
            ynew=[-expm1(-Ly[0]),-expm1(-Ly[1])]
            hyn=h[0]*ynew[0]+h[1]*ynew[1]
            # claimed: h.y' >= phi*(1-0.5*max(Ly)) h.y
            claim=phi*(1-max(Ly)/2)
            assert hyn>=claim*hy*(1-mpf(10)**-40), (r,b,n)
            minratio=min(minratio,hyn/hy)
            y=ynew; n+=1
        u=n
        # two more steps for componentwise floor
        for _ in range(2):
            Ly=L(y); y=[-expm1(-Ly[0]),-expm1(-Ly[1])]
        print("r=%s b=%.0e: exit u=%d (log_phi b=%.1f, u-log_phi b=%.2f)  min step ratio=%.4f  y_(u+2)=(%.3g,%.3g)"%(r,b,u,float(log(b)/log(phi)),float(u-log(b)/log(phi)),float(minratio),float(y[0]),float(y[1])))
print("=== (B) final bound  B/(rho^s b^kappa), B=e*(f^s_i(e^-1/b)-f^s_i(0))")
for r in [mpf('0.05'),mpf('0.25'),mpf(1),mpf(4),mpf(20)]:
    f,q,rho,kappa=setup(r)
    print("r=%s rho=%.6f kappa=%.5f"%(r,rho,kappa))
    # sup over s in 1..120, several b, both types
    sup=0; arg=None
    for b in [2,3,5,10,100,10**4,10**8]:
        lam=mpf(1)/b
        x=[exp(-lam)]*2; z=[mpf(0)]*2
        for s in range(1,121):
            x=f(x); z=f(z)
            for i in (0,1):
                B=exp(1)*(x[i]-z[i])   # exp(lam*b)=e
                ratio=B/(rho**s*mpf(b)**kappa)
                if ratio>sup: sup=ratio; arg=(b,s,i)
    print("   sup ratio over b in {2,3,5,10,1e2,1e4,1e8}, s<=120, both types: %.4f at (b,s,type)=%s"%(float(sup),arg))
    # log-periodicity: one period of log_phi b at s=120
    vals=[]
    for j in range(0,9):
        b=mpf(10)**6*phi**(mpf(j)/8)
        lam=1/b
        x=it(f,[exp(-lam)]*2,120); z=it(f,[mpf(0)]*2,120)
        vals.append(float(exp(1)*(x[0]-z[0])/(rho**120*b**kappa)))
    print("   ratio at s=120, b=1e6*phi^(j/8), j=0..8:",["%.5f"%v for v in vals],"  (j=8 is one full period of log_phi b)")
