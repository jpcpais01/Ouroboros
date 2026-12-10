"""CRAFTSMAN T024: anatomy of the annealed deletions K (why surplus ~ k). For one database solution S at each n:
anneal K, then list the extra free cells u (free in S-K, u not in K) with: their row/col, t(u) = # non-axis S-pairs collinear
with u, and how many of K they 'use' (row partner deleted, column partner deleted).  usage: free_bin db n kappa iters"""
import sys, subprocess, collections
from math import gcd
FREE,DB,n,kap,IT=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,."
cf=[[(AL.index(l[1+i]),i//2) for i in range(2*n)] for l in open(DB,encoding='latin-1').read().split() if (len(l)-1)//2==n]
S=cf[0]; k=int(kap*n); sym=l=None
inp="\n".join(f"{x} {y}" for x,y in S)
o=subprocess.run([FREE,'del',str(n),str(k),IT,'1','1.0','0.05'],input=inp,capture_output=True,text=True).stdout
print(o.splitlines()[0])
K=[tuple(map(int,t.split(','))) for t in o.split('bestK:')[1].split()]
A=[p for p in S if p not in K]; Aset=set(A)
def pairs_through(u,P):
    d=collections.defaultdict(list)
    for p in P:
        dx,dy=p[0]-u[0],p[1]-u[1]; g=gcd(abs(dx),abs(dy)); dx//=g; dy//=g
        if dy<0 or (dy==0 and dx<0): dx,dy=-dx,-dy
        d[(dx,dy)].append(p)
    return {kk:v for kk,v in d.items() if len(v)>=2}
free=[(x,y) for x in range(n) for y in range(n) if (x,y) not in Aset and not pairs_through((x,y),A)]
extra=[u for u in free if u not in K]
print(f"n={n} k={k} |free|={len(free)} extra (not holes)={len(extra)}")
print("K:",sorted(K))
for u in extra:
    pt=pairs_through(u,S); nonaxis=[v for kk,v in pt.items() if kk not in ((1,0),(0,1))]
    print(f" u={u}  t_nonaxis(S)={len(nonaxis)} pairs={nonaxis}  rowK={[p for p in K if p[1]==u[1]]} colK={[p for p in K if p[0]==u[0]]}")
