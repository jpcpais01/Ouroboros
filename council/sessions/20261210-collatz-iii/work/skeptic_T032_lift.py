import numpy as np
NA=70
def pos(m):
    N=2*3**(m-1);M=3**m;p=np.empty(N,dtype=np.int64);v=1
    for k in range(N): p[k]=v; v=(2*v)%M
    return p
prev=np.ones(1,complex)
w=np.exp(2j*np.pi/3)
for m in range(1,11):
    N=2*3**(m-1);M=3**m;p=pos(m);E=np.exp(2j*np.pi*p/M);k=np.arange(N)
    out=np.zeros(N,complex)
    for a in range(1,NA+1): out+=2.0**-a*E[(k-a)%N]*prev[(k-a)%len(prev)]
    if m>=2:
        inv={int(v):i for i,v in enumerate(p)}
        mx=np.zeros(3)
        for x0 in range(1,3**(m-1)):
            if x0%3==0: continue
            L=[out[inv[(x0+t*3**(m-1))%M]] for t in range(3)]
            c=[abs(sum(L[t]*w**(s*t) for t in range(3))/3) for s in range(3)]
            mx=np.maximum(mx,c)
        print(m,"max|c0|,|c1|,|c2| =",mx)
    prev=out
