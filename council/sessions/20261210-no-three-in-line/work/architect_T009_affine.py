# For each n, does EVERY affine permutation graph {(x,(a x+b) mod n)} (gcd(a,n)=1) contain 3 collinear points?
# Report the n for which some affine graph is free of collinear triples (the exceptions), n<=NMAX.
import sys
from math import gcd
def has3(pts):
    for i,(x0,y0) in enumerate(pts):
        seen=set()
        for j,(x1,y1) in enumerate(pts):
            if j==i: continue
            dx,dy=x1-x0,y1-y0; g=gcd(dx,dy); dx//=g; dy//=g
            if dx<0 or (dx==0 and dy<0): dx,dy=-dx,-dy
            if (dx,dy) in seen: return True
            seen.add((dx,dy))
    return False
NMAX=int(sys.argv[1])
for n in range(3,NMAX+1):
    free=[(a,b) for a in range(1,n) if gcd(a,n)==1 for b in range(n) if not has3([(x,(a*x+b)%n) for x in range(n)])]
    print(n, len(free), free[:4], flush=True)
