# SCHOLAR T025: fat points are funnels. (i) monotonicity d(B(y)) >= d(B(n)) for y in O(n) (exact consequence of B(n) subset B(y));
# (ii) dyadic block maxima of d(y)*y^alpha for alpha = 1/2 (=1/h*, C-012 analogue) and alpha = log_3 2; who is the argmax,
#      and is it a point of the orbit of a small n (funnel)?  "src" = smallest n<=10^4 whose orbit contains the argmax.
import numpy as np, sys, math
X=int(sys.argv[1]); V=np.fromfile(sys.argv[2],dtype=np.uint32).astype(np.float64); A=len(V)-1
d=V/(X/2)
def T(n): return n//2 if n%2==0 else (3*n+1)//2
def orbit(n):
    s=set()
    while n not in s: s.add(n); n=T(n)
    return s
orb={n:orbit(n) for n in range(1,10001)}
print("# d(27)=%.4f d(3077)=%.4f d(4616)=%.4f"%(d[27],d[3077],d[4616]))
print("# block [2^j,2^{j+1}):  argmax(d*y^0.5)  value  src(n)  d(src) | argmax(d*y^0.631) value")
for j in range(6,22):
    lo,hi=2**j,min(A,2**(j+1)-1); ys=np.arange(lo,hi+1)
    s1=d[lo:hi+1]*np.sqrt(ys); i1=int(np.argmax(s1)); a1=int(ys[i1])
    s2=d[lo:hi+1]*ys**(math.log(2)/math.log(3)); i2=int(np.argmax(s2)); a2=int(ys[i2])
    src=next((n for n in range(1,10001) if a1 in orb[n]),None)
    print("%2d %9d %7.3f %6s %8s | %9d %7.3f"%(j,a1,s1[i1],src,("%.4f"%d[src]) if src else "-",a2,s2[i2]))
