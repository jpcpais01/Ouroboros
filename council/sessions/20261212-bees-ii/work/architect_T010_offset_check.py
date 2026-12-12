# Check of the functional equation a(phi s) = Phi(a(s)) for the two-type Poisson martingale limit W (r=1),
# against Monte Carlo of W_n, and growth of b_k = a_F(phi^k s0) vs the squaring bound.
import numpy as np, math, mpmath as mp
rng=np.random.default_rng(1)
phi=(1+5**.5)/2; r=1.0
def a_of(s,eps=1e-9):
    # a(s)= Phi^k (s/phi^k * v) with Phi(x)=(e^xF-1+r(e^xM-1), (e^xF-1)/r), v=(1,1/(r phi)); start tiny so 2nd-order error ~eps^2
    k=0
    while s>eps: s/=phi; k+=1
    x=np.array([s,s/(r*phi)])
    # second-order correction of the start: a(s0)=s0*v + O(s0^2) neglected
    for _ in range(k):
        
        if x.max()>700: return np.array([float('inf'),float('inf')])
        eF=math.expm1(x[0]); eM=math.expm1(x[1]); x=np.array([eF+r*eM,eF/r])
    return x
n=11; R=200000
tot=0
res=np.zeros(R); 
for i in range(R):
    zF,zM=1,0
    for _ in range(n):
        nF=rng.poisson(1.0*zF+ (1/r)*zM) if (zF+zM)>0 else 0   # daughters: Poisson(1) per female, Poisson(1/r) per male
        nM=rng.poisson(r*zF) if zF>0 else 0
        zF,zM=nF,nM
    res[i]=(zF+zM/(r*phi))/phi**n
print("E W_n =",res.mean(),"(should be 1)")
for s in (0.2,0.5,0.8):
    mc=math.log(np.exp(s*res).mean()); th=a_of(s)[0]
    print("s=%.1f  MC ln E e^{sW_11} = %.4f   recursion a_F(s) = %.4f"%(s,mc,th))
# growth of b_k
s0=0.3; b=a_of(s0)[0]; print("s0",s0,"b0",b)
bk=[b]
for k in range(1,6):
    bk.append(a_of(s0*phi**k)[0])
print("b_k:",[float('%.4g'%x) for x in bk])
print("e^{b_k}-1 <= b_{k+1}:",[ (math.expm1(bk[k])<=bk[k+1]*(1+1e-6)) for k in range(4)])
