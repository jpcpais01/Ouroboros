# Skeptic T031: band recursion for Phi_k(u*2^s), u small odd non-multiple of 3; records phi(k)=|F_k(0)| ratio to rho*^k for u=1.
import numpy as np, math, sys
AM=64; lam=math.log2(3); rs=lam-1
eta=1-(-(1/lam)*math.log2(1/lam)-(1-1/lam)*math.log2(1-1/lam))
J=int(sys.argv[1]); W=int(sys.argv[2]); us=[int(x) for x in sys.argv[3].split(',')]
for u in us:
    lo_top=-W; hi_top=int(J*lam)+W
    lo0=lo_top-J*AM; F=np.ones(hi_top-lo0+1,complex); Flo=lo0; ratio=[]
    for k in range(1,J+1):
        lo=lo_top-(J-k)*AM; hi=hi_top; n=hi-lo+1; M=3**k; P=2*3**(k-1)
        base=(u*pow(2,(lo-AM)%P,M))%M; ph=np.empty(n+AM); v=base
        for i in range(n+AM): ph[i]=v/M; v=(2*v)%M
        E=np.exp(2j*np.pi*ph); G=np.zeros(n,complex); idx0=np.arange(lo,hi+1)
        for a in range(1,AM+1):
            idx=idx0-a; G+=2.0**-a*E[idx-(lo-AM)]*F[idx-Flo]
        F=G; Flo=lo
        if u==1: ratio.append(abs(F[0-lo])/rs**k)
    s=np.arange(lo,hi+1); a=np.abs(F); i=np.argmax(a)
    print(f"u={u} J={J} sup over s in[{lo_top},{hi_top}] = {a[i]:.6e} at s-J*lam={s[i]-J*lam:.2f}; *J*3^(eta J)={a[i]*J*3**(eta*J):.4f}",flush=True)
    if u==1:
        r=np.array(ratio); m=np.argmax(r); print(f"  max_k<=J |phi(k)|/rho*^k = {r[m]:.4f} at k={m+1}")
