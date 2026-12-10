"""Independent check (pure Python, gcd-normalized directions) of an SA witness: no-three, |A|, free cells.
usage: python3 craftsman_T024_verify_sa.py file_with_bestA_line n"""
import sys
from math import gcd
n=int(sys.argv[2])
A=[tuple(map(int,t.split(','))) for t in open(sys.argv[1]).read().split('bestA:')[1].split()]
def dirs(u,P):
    s=set(); dup=False
    for x,y in P:
        dx,dy=x-u[0],y-u[1]
        if dx==0 and dy==0: continue
        g=gcd(abs(dx),abs(dy)); dx//=g; dy//=g
        if dy<0 or (dy==0 and dx<0): dx,dy=-dx,-dy
        if (dx,dy) in s: dup=True; break
        s.add((dx,dy))
    return dup
Aset=set(A); trip=sum(dirs(a,A) for a in A)
free=sum(1 for x in range(n) for y in range(n) if (x,y) not in Aset and not dirs((x,y),A))
print(f"n={n} |A|={len(Aset)} points-on-a-3-line={trip} free={free} deficit={2*n-len(Aset)} surplus={free-(2*n-len(Aset))}")
