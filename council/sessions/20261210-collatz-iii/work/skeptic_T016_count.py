# SKEPTIC T016: exhaustive test of Lemma A step (c): for odd N in [y,Y) with 1/N weights,
# P(A_n(N)<=A0) <= 2 P_Geom(A_n<=A0) + 2^(A0+2)/(y Z)
import numpy as np, math
from math import comb
for (ly,lY) in ((14,18),(16,20),(18,21)):
    y=1<<ly; Y=1<<lY
    N=np.arange(y|1,Y,2,dtype=np.int64); w=1.0/N; Z=w.sum()
    m=N.copy(); A=np.zeros_like(N)
    worst=0; rows=[]
    for n in range(1,31):
        t=3*m+1; a=np.zeros_like(t)
        while True:
            e=(t%2==0)
            if not e.any(): break
            t[e]//=2; a[e]+=1
        m=t; A+=a
        for A0 in range(n, int(2.2*n)+1):
            lhs=w[A<=A0].sum()/Z
            pg=sum(comb(s-1,n-1)*2.0**-s for s in range(n,A0+1))
            rhs=2*pg+2.0**(A0+2)/(y*Z)
            if lhs/rhs>worst: worst=lhs/rhs; wr=(n,A0,lhs,pg,rhs)
            if lhs>rhs: rows.append((n,A0,lhs,rhs))
    print("window [2^%d,2^%d): violations=%d, max lhs/rhs=%.3f at n=%d A0=%d (lhs %.3e, PGeom %.3e, rhs %.3e)"%(ly,lY,len(rows),worst,*wr))
