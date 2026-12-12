# MGF map G(a,b)=(e^a-1+r(e^b-1),(e^a-1)/r); start theta = s0*(w_F,w_M) with w the Perron left-direction; check G^t stays O(phi^t s0)
import numpy as np
phi=(1+5**.5)/2
for r in [1.0,0.25,4.0]:
    # M^T acts on theta: theta'=(a+r b, a/r); eigenvector for phi: (phi, 1/r)... solve
    w=np.array([phi, 1/r]); 
    for t in [10,20,40]:
        for c in [0.5,1.0,2.0]:
            s0=c*phi**(-t)
            th=s0*w
            for _ in range(t):
                th=np.array([np.expm1(th[0])+r*np.expm1(th[1]), np.expm1(th[0])/r])
            print("r=%g t=%d c=%g  final theta/(w) = %.4f %.4f  (linear prediction c*phi^0... =%g*w)"%(r,t,c,th[0]/w[0],th[1]/w[1],c))
