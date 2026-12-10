"""CRAFTSMAN T017: analyse min-T configurations of the '+' class.
(1) baseline: random sigma -> mean T, distribution of triples by line height h=max(|a|,|b|) and by line length L;
(2) best configs from the annealer dump: same distributions;
(3) Poisson-orbit heuristic for min T: smallest j with log(m!) - mu + j log mu - log j! >= 0, mu = E[T]/4."""
import sys, math, random, re
from collections import Counter, defaultdict
from math import gcd, lgamma, log

def pts_plus(n, sig):
    P=[]
    for x,y in enumerate(sig):
        for X in (x,n-1-x):
            for Y in (y,n-1-y): P.append((X,Y))
    return P

def lines(n, P):
    """return list of (dir(a,b), h, L, k) for lines with k>=3 points"""
    L=defaultdict(set)
    for i in range(len(P)):
        for j in range(i+1,len(P)):
            dx=P[j][0]-P[i][0]; dy=P[j][1]-P[i][1]; g=gcd(dx,dy); a,b=dx//g,dy//g
            if a<0 or (a==0 and b<0): a,b=-a,-b
            c=b*P[i][0]-a*P[i][1]
            L[(a,b,c)].update((i,j))
    out=[]
    for (a,b,c),s in L.items():
        if len(s)>=3:
            x0,y0=P[next(iter(s))]
            Ln=sum(1 for t in range(-2*n,2*n+1) if 0<=x0+t*a<n and 0<=y0+t*b<n)
            out.append(((a,b),max(abs(a),abs(b)),Ln,len(s)))
    return out

def hbin(h): return '1' if h==1 else '2' if h==2 else '3-4' if h<=4 else '5-8' if h<=8 else '>8'
def Lbin(L,n):
    r=L/n
    return '<.25n' if r<.25 else '.25-.5n' if r<.5 else '.5-.75n' if r<.75 else '>=.75n'

def summarize(lst,n):
    hb=Counter(); lb=Counter(); T=0
    for d,h,Ln,k in lst:
        t=math.comb(k,3); T+=t; hb[hbin(h)]+=t; lb[Lbin(Ln,n)]+=t
    return T,hb,lb

if __name__=='__main__':
    dumps=sys.argv[1:]
    best={}
    for f in dumps:
        n=None
        for line in open(f):
            m_=re.match(r'mode=1 n=(\d+)',line)
            if m_: n=int(m_.group(1)); best[n]=[]
            if line.strip().startswith('LINE'):
                mm=re.search(r'dir=\((-?\d+),(-?\d+)\) h=(\d+) L=(\d+) k=(\d+)',line)
                a,b,h,Ln,k=map(int,mm.groups()); best[n].append(((a,b),h,Ln,k))
    random.seed(1)
    HB=['1','2','3-4','5-8','>8']; LB=['<.25n','.25-.5n','.5-.75n','>=.75n']
    print("n | Tmin(SA) | E[T] rand | Tmin/n | Poisson-orbit j* x4 | forced-triple share by h (1,2,3-4,5-8,>8) | random share by h | forced share by L | random share by L")
    tot_f=Counter(); tot_r=Counter()
    for n in sorted(best):
        m=n//2; R=max(4,int(3000/n))
        ET=0; hr=Counter(); lr=Counter()
        for _ in range(R):
            sig=list(range(m)); random.shuffle(sig)
            T,hb,lb=summarize(lines(n,pts_plus(n,sig)),n); ET+=T/R
            for k_,v in hb.items(): hr[k_]+=v/R
            for k_,v in lb.items(): lr[k_]+=v/R
        T,hb,lb=summarize(best[n],n)
        mu=ET/4; lm=lgamma(m+1); j=0
        while lm-mu+j*log(mu)-lgamma(j+1)<0: j+=1
        fs=lambda c,keys,tot: ' '.join('%.2f'%(c[k]/tot if tot else 0) for k in keys)
        print(f"{n} | {T} | {ET:.0f} | {T/n:.2f} | {4*j} | {fs(hb,HB,T)} | {fs(hr,HB,ET)} | {fs(lb,LB,T)} | {fs(lr,LB,ET)}")
        if n>=30:
            for k_ in HB: tot_f[k_]+=hb[k_]/T; tot_r[k_]+=hr[k_]/ET
    k=sum(1 for n in best if n>=30)
    print("mean over n>=30, share by h: forced", ' '.join('%s:%.2f'%(h,tot_f[h]/k) for h in HB), "| random", ' '.join('%s:%.2f'%(h,tot_r[h]/k) for h in HB))
