# CRAFTSMAN T027: independent brute-force check of hyplines.c (lines via canonical (a,b,c) normal form)
import sys, itertools, subprocess, random
from math import gcd
def lines(p,k1,k2):
    S=[(x,k*pow(x,-1,p)%p) for x in range(1,p) for k in (k1,k2)]
    L={}
    for (x1,y1),(x2,y2) in itertools.combinations(S,2):
        a,b=y2-y1,x1-x2; c=a*x1+b*y1; g=gcd(gcd(a,b),c); a,b,c=a//g,b//g,c//g
        if a<0 or (a==0 and b<0): a,b,c=-a,-b,-c
        L.setdefault((a,b,c),set()).update([(x1,y1),(x2,y2)])
    big=[len(v) for v in L.values() if len(v)>=3]
    T=sum(m*(m-1)*(m-2)//6 for m in big)
    La=sum(1 for key,v in L.items() if len(v)>=3 and key[0]==key[1])
    return len(big),T,La
random.seed(1)
for p in (13,17,29,41):
    out=subprocess.run(['/tmp/cr/hyplines',str(p),'1','1'],capture_output=True,text=True,env={'OMP_NUM_THREADS':'1'}).stdout
    rows={}
    for ln in out.splitlines():
        if ln.startswith('PAIR'):
            f=ln.split(); rows[(int(f[1]),int(f[2]))]={kv.split('=')[0]:int(kv.split('=')[1]) for kv in f[3:]}
    keys=random.sample(sorted(rows),min(25,len(rows)))
    bad=0
    for k in keys:
        L,T,La=lines(p,*k); r=rows[k]
        if (L,T,La)!=(r['L'],r['T'],r['La']): bad+=1; print('MISMATCH',p,k,(L,T,La),r)
    print(f"p={p}: {len(keys)} random pairs compared, mismatches={bad}")
