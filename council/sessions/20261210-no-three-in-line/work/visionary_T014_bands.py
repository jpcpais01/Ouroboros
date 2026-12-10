# VISIONARY T014: per-band dispersion of line counts and shadow statistics,
# exhaustive 2n solutions (visionary_T014_vsol_<n>.bin, from visionary_T014_dump.c)
# versus uniform random 2-regular 0/1 matrices (configuration model + rejection = uniform).
# usage: python3 visionary_T014_bands.py n [nrand] [solutions.npy]
import sys, math, numpy as np
from collections import defaultdict
rng=np.random.default_rng(12345)
n=int(sys.argv[1]); NR=int(sys.argv[2]) if len(sys.argv)>2 else 4000
here=__file__.rsplit('/',1)[0]

def load(n):
    b=np.fromfile(f"{here}/visionary_T014_vsol_{n}.bin",dtype=np.uint8)
    return b.reshape(-1,2*n,2).astype(int)

def rand2reg(n):
    while True:
        cols=rng.permutation(np.repeat(np.arange(n),2))
        rows=np.repeat(np.arange(n),2)
        cells=set()
        ok=True
        for r,c in zip(rows,cols):
            if (c,r) in cells: ok=False;break
            cells.add((c,r))
        if ok: return np.array(sorted(cells))

# directions (a,b) primitive, canonical: a>0, or a==0,b==1 ; exclude axes
dirs=[]
for a in range(0,n):
    for b in range(-(n-1),n):
        if math.gcd(a,b)!=1: continue
        if a==0 or b==0: continue
        dirs.append((a,b))
X,Y=np.meshgrid(np.arange(n),np.arange(n),indexing='ij')
Lv={}
for (a,b) in dirs:
    c=b*X-a*Y; Lv[(a,b)]=len(np.unique(c))
height=lambda v:max(abs(v[0]),abs(v[1]))
band=lambda h:int(math.log2(h))     # band k = heights [2^k,2^{k+1})
NB=band(n-1)+1

def stats(S):
    P=defaultdict(int)  # pair count per direction
    t=np.zeros((n,n),int)  # non-axis shadow count t'(g)
    m=len(S)
    for i in range(m):
        for j in range(i+1,m):
            dx=S[j,0]-S[i,0]; dy=S[j,1]-S[i,1]
            if dx==0 or dy==0: continue
            g=math.gcd(dx,dy); a,b=dx//g,dy//g
            if a<0: a,b=-a,-b
            P[(a,b)]+=1
            # grid points on the line, except the pair itself
            x,y=S[i]
            k=0
            while 0<=x-a*(k+1)<n and 0<=y-b*(k+1)<n: k+=1
            x0,y0=x-a*k,y-b*k
            while 0<=x0<n and 0<=y0<n:
                if not((x0==S[i,0] and y0==S[i,1]) or (x0==S[j,0] and y0==S[j,1])): t[x0,y0]+=1
                x0+=a;y0+=b
    Hb=np.zeros(NB); Db=np.zeros(NB); Nb=np.zeros(NB)
    for v in dirs:
        k=band(height(v)); Pv=P.get(v,0)
        Hb[k]+=Pv; Db[k]+=1+Pv/n-2*n/Lv[v]; Nb[k]+=1
    inS=np.zeros((n,n),bool); inS[S[:,0],S[:,1]]=True
    # u(g): number of distinct non-axis lines through g (g not in S) holding >=2 points of S
    u=np.zeros((n,n),int)
    for v in dirs:
        a,b=v; c=b*S[:,0]-a*S[:,1]
        vals,cnt=np.unique(c,return_counts=True)
        for cv in vals[cnt>=2]:
            mask=(b*X-a*Y==cv)&~inS
            u[mask]+=1
    stats.trip=sum(math.comb(int(c),3) for v in dirs for c in np.unique(v[1]*S[:,0]-v[0]*S[:,1],return_counts=True)[1])
    return Hb, Db/Nb, u, inS

def run(confs):
    H=[];D=[];T=[];M=[]
    for S in confs:
        h,d,t,inS=stats(S); H.append(h);D.append(d);T.append(t);M.append(inS); TR.append(stats.trip)
    return np.array(H),np.array(D),np.array(T),np.array(M)
TR=[]

sol=np.load(sys.argv[3]).astype(int) if len(sys.argv)>3 else load(n)
Hs,Ds,Ts,Ms=run(sol)
rnd=[rand2reg(n) for _ in range(NR)]
Hr,Dr,Tr,Mr=run(rnd)
# triples in random configs: sum over S points of t'/3 (t' at S points counts pairs collinear with it)
trip=np.array(TR[len(sol):]); assert max(TR[:len(sol)])==0
print(f"n={n}  solutions={len(sol)}  random={NR}  E[triples random]={trip.mean():.2f}  P(no triple)={np.mean(trip==0):.4f}")
print("band(heights)   pairs: sol mean / rand mean (ratio, z)     dispersion Var/E: sol / rand")
for k in range(NB):
    lo,hi=2**k,min(2**(k+1)-1,n-1)
    hs,hr=Hs[:,k].mean(),Hr[:,k].mean(); sd=Hr[:,k].std()
    print(f"  [{lo:2d},{hi:2d}]   {hs:7.2f} / {hr:7.2f}  ({hs/hr:.3f}, z={(hs-hr)/sd:+.2f})     {Ds[:,k].mean():.3f} / {Dr[:,k].mean():.3f}")
# also conditioned random: random configs with no triple, if any
# shadow statistics, position-normalised: lambda(g)= mean of t' over random configs at off-S cells
def shadow(T,M):
    off=~M
    lam=(T*off).sum(0)/np.maximum(off.sum(0),1)
    res=[]
    for t,o in zip(T,off):
        z=(t-lam)[o]; l=lam[o]
        res.append(((z**2).sum()/l.sum(), (t[o]==0).sum(), t[o].mean(), ((t[o]==0)|(t[o]==1)).sum()))
    return np.array(res)
ss=shadow(Ts,Ms); sr=shadow(Tr,Mr)
print("shadow u(g)=#non-axis lines through empty g with >=2 pts of S; dispersion vs own-population positional mean")
print(f"  dispersion sum(t-lam)^2/sum(lam): sol {ss[:,0].mean():.3f}+-{ss[:,0].std():.3f}   rand {sr[:,0].mean():.3f}+-{sr[:,0].std():.3f}")
print(f"  mean t' off S:                    sol {ss[:,2].mean():.3f}   rand {sr[:,2].mean():.3f}")
print(f"  #empty cells with t'=0 (free):    sol {ss[:,1].mean():.2f}   rand {sr[:,1].mean():.2f}")
print(f"  #empty cells with t'<=1:          sol {ss[:,3].mean():.2f}   rand {sr[:,3].mean():.2f}")
# max concentration of shadows: max_g t'(g)/n
print(f"  max_g t'(g):                      sol {np.mean([t.max() for t in Ts]):.2f}   rand {np.mean([t.max() for t in Tr]):.2f}")
np.savez(f"/tmp/vis/bands_{n}.npz",Hs=Hs,Hr=Hr,Ds=Ds,Dr=Dr,ss=ss,sr=sr)
