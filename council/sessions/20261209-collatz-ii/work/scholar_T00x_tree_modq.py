# SCHOLAR opening round: (1) pressure roots f_d(t)=2^-t+(1/d)(d/2)^t=1; (2) equidistribution mod q of the
# depth-k layer of the backward accelerated-Collatz tree of 1 (inverse branches a(x)=2x, b(x)=(2x-1)/3 if x=2 mod 3).
from mpmath import mp, findroot, mpf
import collections, math
mp.dps=20
for d in [3,5,7]:
    f=lambda t: mpf(2)**(-t)+(mpf(d)/2)**t/d-1
    roots=sorted(set(round(float(findroot(f,g)),6) for g in [0.3,0.6,0.9,1.0,1.5,2.5,4] if True))
    print("d=%d pressure roots"%d, roots, " tilted drift at t=1: (1/2)ln(4/d) =", 0.5*math.log(4/d))
layer=[2]   # depth 1 from root 1 (accelerated: T(2)=1); skip b(2)=1 to avoid the trivial cycle
seen={1,2}
qs=[5,7,11,101,103,1009]
for k in range(2,46):
    new=[]
    for x in layer:
        new.append(2*x)
        if x%3==2:
            y=(2*x-1)//3
            if y not in seen: new.append(y)
    layer=new; seen.update(new)
    if k%5==0:
        out=[]
        for q in qs:
            c=collections.Counter(x%q for x in layer if math.gcd(x,q)==1 or True)
            n=len(layer); tv=0.5*sum(abs(c.get(r,0)/n-1/q) for r in range(q))
            out.append("q=%d TV=%.3f"%(q,tv))
        print("depth",k,"layer size",len(layer),"max",max(layer).bit_length(),"bits;"," ".join(out))
