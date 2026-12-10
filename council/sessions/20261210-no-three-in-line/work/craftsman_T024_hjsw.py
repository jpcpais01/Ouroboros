"""CRAFTSMAN T024, kill test K2 for Architect's Extension-Deficit lemma X.
HJSW construction (as recalled in Kovacs-Nagy-Szabo arXiv:2508.07632, Constr. 2.7): p odd prime, grid
G = [-(p-1)/2, (3p-1)/2] x [0, 2p-1] (a 2p x 2p grid), blocks A00=[1,(p-1)/2]x[(p+1)/2,p-1], B00=[(p+1)/2,p-1]^2,
C00=[1,(p-1)/2]^2, D00=[(p+1)/2,p-1]x[1,(p-1)/2], X_{r,s}=X00+(rp,sp);
T2 = A01,A10,A11, B-10,B-11,B01, C00,C10,C11, D-10,D-11,D00;  S2(c,p) = {xy = c mod p} cap T2, |S2| = 3(p-1).
We shift x by (p-1)/2 so the grid is [0,2p)^2, n = 2p, deficit k = 2n-|S| = p+3, and count free cells |E(S)|
(cells u with S+u no-three) with the C counter craftsman_T024_free.c (./free count n).  X(1/2)-type claim
"|E(A)| < 2n-|A|" is FALSE along the family if free >= p+3.
Also: brute-force cross-check of the C counter on small random sets.
usage: python3 craftsman_T024_hjsw.py /path/to/free_binary"""
import sys, subprocess, random
from math import gcd
FREE=sys.argv[1]
def primes(a,b): return [q for q in range(max(a,3),b) if all(q%d for d in range(2,int(q**.5)+1))]
def blocks(p):
    h=(p-1)//2
    base={'A':((1,h),(h+1,p-1)),'B':((h+1,p-1),(h+1,p-1)),'C':((1,h),(1,h)),'D':((h+1,p-1),(1,h))}
    keep=[('A',0,1),('A',1,0),('A',1,1),('B',-1,0),('B',-1,1),('B',0,1),('C',0,0),('C',1,0),('C',1,1),('D',-1,0),('D',-1,1),('D',0,0)]
    for X,r,s in keep:
        (x0,x1),(y0,y1)=base[X]; yield (x0+r*p,x1+r*p,y0+s*p,y1+s*p)
def hjsw(p,c):
    h=(p-1)//2; S=[]
    for x0,x1,y0,y1 in blocks(p):
        for x in range(x0,x1+1):
            for y in range(y0,y1+1):
                if (x*y-c)%p==0: S.append((x+h,y))
    return S
def run(n,S):
    out=subprocess.run([FREE,'count',str(n)],input="\n".join(f"{x} {y}" for x,y in S),capture_output=True,text=True).stdout
    d=dict(kv.split('=') for kv in out.split()); return {k:int(v) for k,v in d.items()}
def brute(n,S):
    Sset=set(S); f=0
    for gx in range(n):
        for gy in range(n):
            if (gx,gy) in Sset: continue
            seen=set(); ok=True
            for x,y in S:
                dx,dy=x-gx,y-gy; g=gcd(abs(dx),abs(dy)); dx//=g; dy//=g
                if dy<0 or (dy==0 and dx<0): dx,dy=-dx,-dy
                if (dx,dy) in seen: ok=False; break
                seen.add((dx,dy))
            f+=ok
    return f
# cross-check on small random no-three sets
rng=random.Random(1)
for t in range(6):
    n=rng.randrange(6,14); S=[]
    cells=[(x,y) for x in range(n) for y in range(n)]; rng.shuffle(cells)
    for u in cells:
        T=S+[u]
        if run(n,T)['triples']==0: S=T
        if len(S)>=int(1.2*n): break
    r=run(n,S); b=brute(n,S); print(f"check n={n} |A|={len(S)} C free={r['free']} brute={b} {'OK' if r['free']==b else 'MISMATCH'}")
print(" p    n=2p  |S|  triples  deficit k=p+3  free |E|  surplus |E|-k  free/k   (c = several values)")
for p in primes(5,200)+[211,251,307,401]:
    res=[]
    for c in sorted(set([1,2,p-1,(p-1)//2]+random.Random(p).sample(range(1,p),min(4,p-1)))):
        S=hjsw(p,c); n=2*p; r=run(n,S); assert r['|A|']==3*(p-1) and r['triples']==0, (p,c,r)
        res.append((c,r['free'],r['surplus']))
    fr=[f for _,f,_ in res]; sp=[s for _,_,s in res]
    print(f"{p:4d} {2*p:5d} {3*(p-1):5d}   0      {p+3:5d}     {min(fr):4d}..{max(fr):<5d}  {min(sp):5d}..{max(sp):<5d}  {max(fr)/(p+3):.2f}",flush=True)
