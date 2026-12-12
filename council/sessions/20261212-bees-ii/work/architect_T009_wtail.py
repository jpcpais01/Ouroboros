# Architect T009: upper-tail exponent of the two-type Poisson martingale limit W via the exact
# functional equation  psi(s)=f(psi(s/phi)),  a_i=ln psi_i:
#   a_F(s)=expm1(a_F(s/phi))+r*expm1(a_M(s/phi)),  a_M(s)=expm1(a_F(s/phi))/r
# Chernoff/Legendre: cost(x)=sup_s (s x - a_F(s)); L(x)=cost(x)/x  (P(W>x) <= exp(-x L(x))).
# Then predicted offset  log_phi L(ln N).  r=1.
import mpmath as mp, math, sys
mp.mp.dps=30
phi=(1+mp.sqrt(5))/2; r=mp.mpf(1)
v=(mp.mpf(1),1/(r*phi))
def a_of(s):
    # start at s0 = s/phi^k tiny, series a_i ~ s0 v_i (+ second order ignored; s0 ~1e-12)
    k=0; s0=mp.mpf(s)
    while s0>mp.mpf('1e-12'): s0/=phi; k+=1
    aF=s0*v[0]; aM=s0*v[1]
    for _ in range(k):
        eF=mp.expm1(aF); eM=mp.expm1(aM)
        aF,aM = eF+r*eM, eF/r
        if aF>mp.mpf(10)**(10**5): return mp.inf
    return aF
def cost(x):
    x=mp.mpf(x)
    f=lambda ls: -(mp.e**ls*x - a_of(mp.e**ls)) if a_of(mp.e**ls)!=mp.inf else mp.mpf(10)**50
    # coarse grid in ln s then refine
    best=None
    for i in range(-400,400):
        ls=mp.mpf(i)/50
        val=-f(ls)
        if best is None or val>best[0]: best=(val,ls)
    return best[0]
print("x, L(x)=cost/x, log_phi L(ln N) for N=x_ln... ")
for e in [1,2,3,5,8,12,20,40,80,150,300]:
    x=mp.mpf(10)**e
    c=cost(x); print(e, mp.nstr(c/x,6), mp.nstr(mp.log(c/x)/mp.log(phi),5), " ln x=",mp.nstr(mp.log(x),5))
print("--- predicted offset gain  log_phi L(ln N) - log_phi L(ln 1e4)  (one-type constant dropped) ---")
base=None
for e in [2,4,6,8,10,15,20,30,50,100,300]:
    x=mp.log(mp.mpf(10)**e); c=cost(x); L=c/x
    val=mp.log(L)/mp.log(phi)
    if e==4: base=val
    print("N=1e%d x=lnN=%s L=%s log_phi L=%s"%(e,mp.nstr(x,5),mp.nstr(L,5),mp.nstr(val,5)))
print("ln ln ln N / ln phi:", [ (e, float(mp.log(mp.log(mp.log(mp.mpf(10)**e)))/mp.log(phi))) for e in [2,4,6,10,20,30,100,300]])
