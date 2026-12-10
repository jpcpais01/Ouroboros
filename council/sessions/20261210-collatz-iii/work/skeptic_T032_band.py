# Skeptic T031: independent recomputation of F_k(s)=Phi_k(2^s) (Craftsman T028 band method), own code.
# Direct (non-filter) recursion F_k(s)=sum_{a=1}^{AM} 2^-a e(<2^(s-a)>_{3^k}/3^k) F_{k-1}(s-a), truncation 2^-AM.
import numpy as np, math, sys
AM=64
lam=math.log2(3); eta=1-(-(1/lam)*math.log2(1/lam)-(1-1/lam)*math.log2(1-1/lam))
J=int(sys.argv[1]); W=int(sys.argv[2])  # target window half-width around J*lam, and also around 0
targets=[(int(J*lam)-W, int(J*lam)+W), (-W, W)]
lo_top=min(t[0] for t in targets); hi_top=max(t[1] for t in targets)
# at level k need s in [lo_top-(J-k)*AM, hi_top]
def phases(k,lo,hi):
    M=3**k; n=hi-lo+1
    base=pow(2,lo%(2*3**(k-1)) if k>0 else 0, M) if k>0 else 0
    out=np.empty(n); v=base
    for i in range(n):
        out[i]=v/M; v=(2*v)%M
    return out
lo0=lo_top-J*AM
F=np.ones(hi_top-lo0+1,complex); Flo=lo0
res={}
for k in range(1,J+1):
    lo=lo_top-(J-k)*AM; hi=hi_top; n=hi-lo+1
    # need F_{k-1}(s-a) for s in [lo,hi], a in 1..AM -> indices s-a-Flo
    ph=phases(k,lo-AM,hi)  # phase for t=s-a in [lo-AM,hi]
    E=np.exp(2j*np.pi*ph)
    G=np.zeros(n,complex)
    for a in range(1,AM+1):
        idx=np.arange(lo,hi+1)-a
        G+=2.0**-a*E[idx-(lo-AM)]*F[idx-Flo]
    F=G; Flo=lo
    if k in (10,14,18,50,100,200,300,400) or k==J:
        s=np.arange(lo,hi+1)
        m1=(s>=targets[0][0])&(s<=targets[0][1]); m2=(s>=targets[1][0])&(s<=targets[1][1])
        a=np.abs(F)
        i1=np.argmax(np.where(m1,a,0)); 
        print(f"k={k} sup_bandHigh={a[i1]:.6e} at s-k*lam={s[i1]-k*lam:.2f}  sup*k*3^(eta k)={a[i1]*k*3**(eta*k):.4f}  sup_near0={np.max(np.where(m2,a,0)):.3e} phi(k)=|F(0)|={a[s==0][0]:.4e}",flush=True)
