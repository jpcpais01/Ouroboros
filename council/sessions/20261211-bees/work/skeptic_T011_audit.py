"""Skeptic audit of craftsman_T009 foam: gradient FD, edge-filtered side counter, Burgers/row-count, restarts."""
import sys, json, numpy as np
sys.path.insert(0,'.')
import craftsman_T009_foam as F
# 1. gradient check at random (unrelaxed + relaxed) points
for (nw,nd,jit) in ((16,13,0.1),(12,10,0.15),(24,14,0.1)):
    pts,A0,box,reg=F.build_rows(1.0,nw/nd,nw,nd,ncol=4,jitter=jit,seed=5)
    f=F.Foam(pts,A0,box,K=100.)
    E,g=f.energy_grad(pts.ravel()); rng=np.random.default_rng(1)
    worst=0
    for t in range(6):
        d=rng.standard_normal(pts.size); d/=np.linalg.norm(d)
        h=1e-6
        fd=(f.energy_grad((pts.ravel()+h*d),False)-f.energy_grad((pts.ravel()-h*d),False))/(2*h)
        worst=max(worst,abs(fd-g@d)/max(abs(g@d),1e-9))
    print('grad check',nw,nd,'worst rel dir-deriv err %.2e'%worst)
# 2. edge-filtered sides on stored relaxed configs
o=json.load(open('craftsman_T009_scan.json'))
def sides_filtered(x,A0,box,eps):
    f=F.Foam(np.array(x),np.array(A0),box,K=100.); f.energy_grad(f.x.ravel(),False)
    S=f.last['S']; v=f.last['v']; N=f.N; nb=[set() for _ in range(N)]
    # edge lengths from tri neighbours
    tri=f.last['tri']; nbr=tri.neighbors; T=len(S)
    for k in range(3):
        for t in range(T):
            n_=nbr[t,k]
            if n_<0 or t>n_: continue
            i=S[t,(k+1)%3]; j=S[t,(k+2)%3]
            L=np.linalg.norm(v[t]-v[n_])
            if L>eps:
                if i<N: nb[i].add(int(j))
                if j<N: nb[j].add(int(i))
    return np.array([len(s) for s in nb]), np.array(sorted([0]))
mism=0; mins=[]
for d in o:
    for eps in (1e-3,):
        n,_=sides_filtered(d['x'],d['A0'],d['box'],eps)
        if (n!=np.array(d['nsides'])).any(): mism+=1
print('runs where filtered counter (eps 1e-3) differs from original:',mism,'of',len(o))
# smallest voronoi edge in best configs
import collections
small=[]
for d in o[:]:
    f=F.Foam(np.array(d['x']),np.array(d['A0']),d['box'],K=100.); f.energy_grad(f.x.ravel(),False)
    tri=f.last['tri'];S=f.last['S'];v=f.last['v'];N=f.N;nbr=tri.neighbors
    Ls=[]
    for k in range(3):
        for t in range(len(S)):
            n_=nbr[t,k]
            if n_<0 or t>n_: continue
            i=S[t,(k+1)%3];j=S[t,(k+2)%3]
            if i<N or j<N: Ls.append(np.linalg.norm(v[t]-v[n_]))
    small.append(min(Ls))
small=np.array(small); print('min Voronoi edge length across runs: min %.2e, #<0.02: %d, #<1e-3: %d'%(small.min(),(small<0.02).sum(),(small<1e-3).sum()))
