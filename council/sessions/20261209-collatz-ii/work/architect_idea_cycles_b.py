# Counter-models for the cycle half: positive cycles of 3x+b (= T on rationals a/b) for small odd b; 3x-1 (= negative integers).
import math
def cycles(b, A=20000, K=5000):
    found={}
    for a in range(1,A,2):
        x=a; seen={}
        for k in range(K):
            if x in seen:
                cyc=[]; y=x
                while True:
                    cyc.append(y); y=(3*y+b)//2 if y&1 else y//2
                    if y==x: break
                mn=min(cyc); m=sum(1 for t in cyc if t&1)
                found[mn]=(len(cyc),m); break
            seen[x]=k; x=(3*x+b)//2 if x&1 else x//2
    return found
for b in (1,5,7,11,13,17,-1):
    f=cycles(b) if b>0 else {k:v for k,v in cycles(1,A=1).items()}
    if b==-1:
        # negative integers under 3x+1 == positive integers under 3x-1
        f=cycles(-1)
    print(f"b={b}: cycles (min elt: length K, odd steps m, m/K vs log3(2)={math.log(2)/math.log(3):.4f}):",
          {mn:(K,m,round(m/K,4)) for mn,(K,m) in sorted(f.items())})
