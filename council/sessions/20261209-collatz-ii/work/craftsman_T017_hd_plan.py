# For all cycle types (K,m), K<=KMAX: X*(K,m) = rigorous upper bound for min|x| on any cycle of that type.
# HD can fail at reduced denominator b only if b | D=2^K-3^m and 17b < X*.  For each b, N_b^{sign} = b*max X*
# over such types; a forward search of n -> n/2, (3n +- b)/2 over n<=N_b then certifies HD for all K<=KMAX.
import sys, math, json
from mpmath import mp, log, exp
mp.dps=50
KMAX=int(sys.argv[1]); C=float(sys.argv[2]) if len(sys.argv)>2 else 17
need={}   # (b,sign) -> (maxX, list of types)
res=[]
for K in range(2,KMAX+1):
    m0=int(K*math.log(2)/math.log(3))
    ms=[]
    for direction in (range(m0,0,-1), range(m0+1,K)):
        for m in direction:
            d=K*log(2)-m*log(3)
            X=1/(3*(exp(d/m)-1)) if d>0 else 1/(3*(1-exp(d/m)))
            if X<=C: break      # X* is monotone moving away from the critical line
            ms.append((m,d,X))
    for m,d,X in ms:
        X=float(X); bstar=int(X/C); D=abs(2**K-3**m); sign=1 if d>0 else -1
        for b in range(1,bstar+1,2):
            if b%3==0 or D%b: continue
            key=(b,sign); cur=need.get(key,(0,None))
            if X>cur[0]: need[key]=(X,(K,m))
        if X>1000: res.append((K,m,float(d),X))
tot=0
rows=[]
for (b,s),(X,t) in sorted(need.items()):
    N=int(b*X)+1; tot+=N; rows.append((b,s,N,t))
print("resonant types X*>1000:",[(K,m,f"{d:.2e}",round(X)) for K,m,d,X in res][:60])
print("#(b,sign) pairs",len(rows)," total starts",f"{tot:.3g}", " max b", max(r[0] for r in rows))
with open(f"/tmp/cw/hdplan_{KMAX}_C{C:g}.txt","w") as f:
    for b,s,N,t in rows: f.write(f"{b} {s} {N} {t[0]} {t[1]}\n")
big=sorted(rows,key=lambda r:-r[2])[:15]
print("largest searches:",big)
