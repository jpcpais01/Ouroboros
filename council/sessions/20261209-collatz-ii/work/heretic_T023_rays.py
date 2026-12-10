# HERETIC T023: fat rays numerically. d(a) ~ V[a]/(X/2) from heretic_T023_visits.c (window (X/2,X]).
# (1) greedy fattest backward ray from root 4 (d(B(4))=1 given Collatz below X);
# (2) M_N = max over generation-N nodes y<=AREL of d(y): an upper bound for the mass of ANY ray
#     through generation N (d is nonincreasing along rays), as long as all fat nodes are <= AREL.
import numpy as np, sys, math
X=int(sys.argv[1]); fn=sys.argv[2]; AREL=int(sys.argv[3]) if len(sys.argv)>3 else 4_000_000
V=np.fromfile(fn,dtype=np.uint32).astype(np.float64); A=len(V)-1
d=V/(X/2); kap=2/math.log(4/3)
def kids(x):
    k=[2*x]
    if x%3==2: k.append((2*x-1)//3)
    return k
print("# greedy fattest ray from 4; X=%d"%X)
print("# N  x_N  d(x_N)  x*d/kappa  sibling_frac  d_N/d_{N-1}")
x=4; N=0; prev=d[x]
while True:
    ks=[k for k in kids(x) if k<=A]
    if len(ks)<len(kids(x)) or x>AREL: break
    ks.sort(key=lambda k:-d[k]); y=ks[0]
    sib = d[ks[1]]/d[x] if len(ks)>1 else 0.0
    N+=1
    print("%3d %10d %.6e %8.4f %7.4f %7.4f"%(N,y,d[y],y*d[y]/kap,sib,d[y]/d[x]))
    x=y
print("# generation maxima from root 4: N, #nodes<=AREL, max d, argmax, sum d over gen (<=AREL), max over nodes>AREL? (count)")
gen=[4]
for N in range(1,61):
    new=[]
    for x in gen:
        for k in kids(x): new.append(k)
    gen=[y for y in new if y<=AREL]; over=len(new)-len(gen)
    if not gen: break
    ds=d[gen]; i=int(np.argmax(ds))
    print("%3d %8d %.6e %10d %.5f  over=%d"%(N,len(gen),ds[i],gen[i],ds.sum(),over))
