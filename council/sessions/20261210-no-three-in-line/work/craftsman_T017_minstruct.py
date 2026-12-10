"""CRAFTSMAN T017: line structure of ALL exact min-T '+' configurations (from plusbb count-mode SIG lines).
For each forced line: direction, h, grid length L, distance of the line from the centre, k; and whether the
forced triples sit at the board's edge (some point of the triple in the outer 10% frame)."""
import sys,re,glob,math
from collections import Counter
sys.path.insert(0,'.')
from craftsman_T017_analyze import pts_plus
from math import gcd
def rich(n,P):
    from collections import defaultdict
    L=defaultdict(set)
    for i in range(len(P)):
        for j in range(i+1,len(P)):
            dx=P[j][0]-P[i][0]; dy=P[j][1]-P[i][1]; g=gcd(dx,dy); a,b=dx//g,dy//g
            if a<0 or (a==0 and b<0): a,b=-a,-b
            L[(a,b,b*P[i][0]-a*P[i][1])].update((i,j))
    return [(k,sorted(s)) for k,s in L.items() if len(s)>=3]
for f in sorted(glob.glob('/tmp/cr17/sig*.out'),key=lambda s:int(re.findall(r'\d+',s)[-1])):
    n=int(re.findall(r'\d+',f)[-1]); sigs=[list(map(int,l.split(':')[1].split())) for l in open(f) if l.startswith('SIG')]
    # sigma in file is indexed by x (sig[x]); keep distinct up to transpose (sigma <-> sigma^-1)
    hs=Counter(); seen=set(); reps=0; desc=[]
    for s in sigs:
        inv=[0]*len(s)
        for x,y in enumerate(s): inv[y]=x
        key=min(tuple(s),tuple(inv))
        if key in seen: continue
        seen.add(key); reps+=1
        P=pts_plus(n,s); R=rich(n,P)
        T=sum(math.comb(len(v),3) for k,v in R)
        orb=set()
        for (a,b,c),v in R:
            h=max(abs(a),abs(b)); orb.add((min(abs(a),abs(b)),max(abs(a),abs(b))))
            hs[h]+=1
        desc.append(f"T={T} lineclasses={sorted(orb)} lines={len(R)}")
    print(f"n={n}: {len(sigs)} minimisers ({reps} up to transpose); h-histogram of forced lines {dict(sorted(hs.items()))}")
    for d in desc[:4]: print("   ",d)
