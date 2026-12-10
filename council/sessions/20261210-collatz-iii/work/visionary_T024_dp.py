import numpy as np, sys, math
J=int(sys.argv[1]); AMAX=64
Phi=np.ones(1,dtype=np.complex128); res={}
for j in range(1,J+1):
    q=3**j; xi=np.arange(q,dtype=np.int64); inv2=pow(2,-1,q); cur=xi.copy()
    out=np.zeros(q,dtype=np.complex128); w=1.0
    for a in range(1,AMAX+1):
        cur=(cur*inv2)%q; w*=0.5
        out+=w*np.exp(2j*np.pi*cur/q)*Phi[cur%(q//3)]
    Phi=out
    # discrete log of units: xi = +-2^s
    units=(xi%3!=0)
    ab=np.abs(Phi)
    # major arcs: +-2^s, s in [-C, j*log2(3)+C]
    C=3; maj=set()
    for s in range(-C, int(j*math.log2(3))+C+1):
        v=pow(2,s,q) if s>=0 else pow(inv2,-s,q)
        maj.add(v); maj.add((-v)%q)
    mask=units.copy(); mask[list(maj)]=False
    mx=ab[units].max()
    if mask.sum()==0:
        res[j]=Phi.copy(); continue
    mn=ab[mask].max(); amn=xi[mask][ab[mask].argmax()]
    phi1=Phi[1]
    rms=np.sqrt((ab[mask]**2).mean())
    print(f"j={j:2d} sup={mx:.5f} sup_minor={mn:.5f} (xi={amn}, xi/q={amn/q:.4f}) rms_minor*3^(j/2)={rms*3**(j/2):.3f} |phi(j)|={abs(phi1):.5f} #major={len(maj)}",flush=True)
    res[j]=Phi.copy() if j<=12 else None
np.save('phi12.npy',res[12]); np.save('phi11.npy',res[11]);np.save('phi10.npy',res[10])
