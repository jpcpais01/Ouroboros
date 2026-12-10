# INTUITIONIST T013: decode Flammenkamp's s26/s28 pictures (pixel grid with a 3-pixel border; '.' = point),
# verify: 2 per row/col, no three collinear (brute force), reflection symmetry; print folded sequence w_y.
import sys, itertools
from math import gcd
def load_gif(f):
    from PIL import Image
    im=Image.open(f).convert('L'); W,H=im.size; px=im.load(); n=W-6
    return n,[(x-3,y-3) for y in range(H) for x in range(W) if px[x,y]>=128]
def verify(n,P):
    S=set(P); ok=True
    rows=[sum(1 for p in P if p[1]==y) for y in range(n)]; cols=[sum(1 for p in P if p[0]==x) for x in range(n)]
    print('n',n,'points',len(P),'rows all 2:',set(rows)=={2},'cols all 2:',set(cols)=={2})
    bad=0
    for a,b,c in itertools.combinations(P,3):
        if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])==0: bad+=1
    print('collinear triples:',bad)
    sx=set((n-1-x,y) for x,y in P)==S; sy=set((x,n-1-y) for x,y in P)==S
    sd=set((y,x) for x,y in P)==S; sa=set((n-1-y,n-1-x) for x,y in P)==S
    r2=set((n-1-x,n-1-y) for x,y in P)==S; r4=set((n-1-y,x) for x,y in P)==S
    print('symmetries: x-mirror',sx,'y-mirror',sy,'diag',sd,'antidiag',sa,'rot180',r2,'rot90',r4)
    return sx,sy
if __name__=='__main__':
    for f in sys.argv[1:]:
        n,P=load_gif(f); sx,sy=verify(n,P)
        if sy and not sx: P=[(y,x) for x,y in P]   # transpose so the mirror is x -> n-1-x
        w=[None]*n
        for x,y in P:
            X=2*x-(n-1)
            w[y]=abs(X)
        print('folded w_y (doubled centred |x|):',w)
        print('board:'); 
        for y in range(n): print(''.join('o' if (x,y) in set(P) else '.' for x in range(n)))
