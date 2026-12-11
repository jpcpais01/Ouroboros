import gzip, json, glob, re, sys
from fractions import Fraction as Fr
W='/home/user/Ouroboros/council/sessions/20261211-tsp/work/'
def load(n):
    out=[]
    for l in open('/tmp/tsp/dl/vertices%d.txt'%n):
        l=l.strip()
        if not l or l.startswith('c'): continue
        vals=[Fr(t) for t in l.split()]
        assert len(vals)==n*(n-1)//2, (n,len(vals))
        d={}; k=0
        for a in range(n):
            for b in range(a+1,n):
                if vals[k]!=0: d[(a,b)]=vals[k]
                k+=1
        out.append(d)
    return out
chp={n:load(n) for n in (8,9,10)}
print({n:len(v) for n,v in chp.items()})
seen={}; bad=0
for f in sorted(glob.glob(W+'craftsman_T027_htr_certs_chp*')):
    for l in gzip.open(f,'rt'):
        r=json.loads(l)
        m=re.match(r'CHP n=(\d+) #(\d+)',r['inst'])
        n,i=int(m.group(1)),int(m.group(2))
        if (n,i) in seen: continue
        d={tuple(sorted(e)):Fr(v) for e,v in zip(r['edges'],r['x'])}
        seen[(n,i)]=1
        if d!=chp[n][i]: bad+=1
import collections
c=collections.Counter(n for n,i in seen)
print('instances in certificate files:',dict(c),'mismatches with the CHP list (same index, same labelling):',bad)
print('all indices present:',all((n,i) in seen for n in chp for i in range(len(chp[n]))))
