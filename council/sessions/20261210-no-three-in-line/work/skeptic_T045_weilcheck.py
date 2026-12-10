# SKEPTIC T045: exhaustive check of WeilH and HasseH exactly as defined in Minorant.lean,
# for ALL pairs k1 != k2 in F_p^*, small primes. Independent of heretic_T035_hypcheck.py (which sampled 40 pairs).
import numpy as np, sys
for p in [5,7,11,13,17,19,23,29,31,37,41]:
    worstW=0; worstH=1e9; badW=[]; badH=[]
    X1,Y1,X2=np.meshgrid(np.arange(p),np.arange(p),np.arange(p),indexing='ij')
    for k1 in range(1,p):
        for k2 in range(1,p):
            if k1==k2: continue
            ind=((X1*Y1-k1)%p==0)&((X2*(X1+Y1-X2)-k2)%p==0)
            card=int(ind.sum())
            F=np.fft.fftn(ind.astype(float))   # sum_P e(-h.P); |.| same as e(+h.P)
            F[0,0,0]=0
            m=np.abs(F).max()/np.sqrt(p)
            worstW=max(worstW,m)
            if m>8+1e-9: badW.append((k1,k2,m))
            slack=card-(p-3-2*np.sqrt(p))
            worstH=min(worstH,slack)
            if slack< -1e-9: badH.append((k1,k2,card))
    print(f"p={p}: pairs={(p-1)*(p-2)}  max|S_h|/sqrt p={worstW:.3f}  min Hasse slack={worstH:.3f}  WeilH fails={len(badW)}  HasseH fails={len(badH)}",flush=True)
