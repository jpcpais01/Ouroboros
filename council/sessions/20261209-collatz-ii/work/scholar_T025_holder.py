# SCHOLAR T025: Hölder (Frostman) form of "no fat point": d(B(y)) <= C y^{-alpha}, alpha = log_3 2.
# Extremal candidates y = 3^k - 1 (the -1 ladder: g ~ (3/2)^k = y^{log_3(3/2)}, d ~ kappa g / y).
import numpy as np, sys, math
X=int(sys.argv[1]); V=np.fromfile(sys.argv[2],dtype=np.uint32).astype(np.float64); A=len(V)-1
d=V/(X/2); al=math.log(2)/math.log(3)
print("# X=%d alpha=log_3 2=%.4f"%(X,al))
print("# k  y=3^k-1  d(y)  d*y^alpha | blockmax over [3^k/2, 3^k*1.5): argmax, d*y^alpha, argmax mod 3^j depth")
for k in range(4,14):
    y=3**k-1
    lo=int(3**k/2); hi=min(A,int(1.5*3**k))
    ys=np.arange(lo,hi+1); s=d[lo:hi+1]*ys**al; i=int(np.argmax(s)); a=int(ys[i])
    j=0
    while (a+1)%3**(j+1)==0: j+=1
    print("%2d %8d %.4e %7.3f | %8d %7.3f v3(a+1)=%d"%(k,y,d[y],d[y]*y**al,a,s[i],j))
