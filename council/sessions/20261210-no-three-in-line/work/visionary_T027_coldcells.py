"""VISIONARY T027: cold-cell / cold-row profile (C-065, H-count C-061).
For a 2n set S in [n]^2 and a cell x not in S, sigma(x) = number of NON-horizontal lines through x carrying 2 points of S
(= #points of S off x's row  -  #distinct directions from x to them, since each line through x carries <=2 points).
Reduction proven in T027: with a uniformly random row order, the probability that x is still open (on no secant of the
revealed rows R, |R| = tau n) is <= (1 - tau^2)^{sigma(x)/3}  (secant graph at x has max degree 2 -> matching >= sigma/3,
uniform-subset indicators are negatively associated).  So H-count <= cold-cell count  CC(delta,beta).
Here we measure: mean sigma, cold fractions, the rigorous bound vs the exact simulated E U at tau, row profile.
Usage: python3 -I visionary_T027_coldcells.py /path/known_solutions
"""
import sys, math, random
import numpy as np
AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,."
def decode(l):
    n=(len(l)-1)//2
    return n,[(AL.index(l[1+i]),i//2) for i in range(2*n)]

def secants(n,P):
    """returns sigma (n x n array, -1 on S) and list of (cellindex,rowA,rowB) of non-horizontal secants through cells."""
    A=np.array(P); ax=A[:,0]; ay=A[:,1]
    X,Y=np.meshgrid(np.arange(n),np.arange(n),indexing='xy'); X=X.ravel(); Y=Y.ravel()
    dx=ax[None,:]-X[:,None]; dy=ay[None,:]-Y[:,None]
    g=np.gcd(np.abs(dx),np.abs(dy)); g[g==0]=1
    ux=dx//g; uy=dy//g
    s=np.where(uy<0,-1,1); s=np.where((uy==0)&(ux<0),-1,s)
    ux*=s; uy*=s
    key=(ux+n)*(2*n+1)+uy
    key=np.where(dy==0, -1-np.arange(len(P))[None,:], key)   # horizontal: unique dummy keys (excluded)
    inS=np.zeros(n*n,bool); inS[ay*n+ax]=True
    order=np.argsort(key,axis=1); ks=np.take_along_axis(key,order,axis=1)
    dup=(ks[:,1:]==ks[:,:-1])&(ks[:,1:]>=0)
    sig=dup.sum(1)
    ci,cj=np.nonzero(dup)
    pa=order[ci,cj]; pb=order[ci,cj+1]
    keep=~inS[ci]
    sec=np.stack([ci[keep],ay[pa[keep]],ay[pb[keep]]],1)
    sig=np.where(inS,-1,sig)
    return sig.reshape(n,n), sec, inS

def sim_U(n,sec,inS,tau,reps,rng):
    """exact Monte Carlo of E U_r for random row subset R of size round(tau*(n-1)) among rows != r, averaged over r."""
    m=int(round(tau*(n-1))); tot=0.0; cnt=0
    cell=sec[:,0]; ra=sec[:,1]; rb=sec[:,2]; crow=cell//n
    for _ in range(reps):
        perm=rng.permutation(n); R=np.zeros(n,bool); R[perm[:m]]=True
        cov=np.zeros(n*n,bool); live=R[ra]&R[rb]; cov[cell[live]]=True
        unc=(~cov).reshape(n,n).sum(1)       # uncovered cells per row (includes S's own 2 points)
        tot+=unc[~R].mean(); cnt+=1
    return tot/cnt

def rand2reg(n,rng):
    while True:
        s=list(range(n)); t=list(range(n)); rng.shuffle(s); rng.shuffle(t)
        if all(s[y]!=t[y] for y in range(n)): return [(s[y],y) for y in range(n)]+[(t[y],y) for y in range(n)]

def profile(n,P,rng,taus=(0.5,0.75),reps=20):
    sig,sec,inS=secants(n,P)
    v=sig[sig>=0].astype(float); mu=v.mean(); L=math.log(n)
    out=dict(mu=mu, var_over_mu=v.var()/mu, f0=(v==0).mean(), fhalf=(v<0.5*mu).mean(), fL=(v<0.5*L).mean())
    # row profile: per row, fraction of cells with sigma < mu/2
    rowcold=np.array([(sig[r][sig[r]>=0]<0.5*mu).mean() for r in range(n)])
    out['maxrowcold']=rowcold.max(); out['rows_half_cold']=(rowcold>0.5).mean()
    for tau in taus:
        c=-math.log(1-tau*tau)/3
        bound=2+np.exp(-c*v).sum()/n          # rigorous: E_sigma U_i <= 2 + (1/n) sum_{x notin S} (1-tau^2)^{sigma/3}
        exact=sim_U(n,sec,inS,tau,reps,rng)
        pois=2+np.exp(-tau*tau*v).sum()/n     # heuristic independent-secant value (Heretic T017)
        out[f'U{tau}']=exact; out[f'B{tau}']=bound; out[f'P{tau}']=pois
        out[f'beta{tau}']=1-math.log(exact)/L
    return out

if __name__=="__main__":
    rng=np.random.default_rng(27); prng=random.Random(27)
    by={}
    for l in open(sys.argv[1],encoding='latin-1').read().split():
        n,P=decode(l); by.setdefault(n,[]).append(P)
    NS=int(sys.argv[2]) if len(sys.argv)>2 else 6
    keys=['mu','var_over_mu','f0','fhalf','fL','maxrowcold','rows_half_cold','U0.5','P0.5','B0.5','beta0.5','U0.75','P0.75','B0.75','beta0.75']
    print("n kind #  "+"  ".join(keys))
    for n in [10,12,16,20,24,28,32,36,40,46,52]:
        if n not in by: continue
        sols=by[n]; idx=prng.sample(range(len(sols)),min(NS,len(sols)))
        for kind,sets in (("sol",[sols[i] for i in idx]),("rnd",[rand2reg(n,prng) for _ in range(NS)])):
            res=[profile(n,P,rng) for P in sets]
            m={k:np.mean([r[k] for r in res]) for k in keys}
            print(f"{n:3d} {kind} {len(sets):2d} "+"  ".join(f"{m[k]:.4g}" for k in keys),flush=True)
