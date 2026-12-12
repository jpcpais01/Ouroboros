"""Monte Carlo of the EXACT one-founder descendant chain (T002 E1) to estimate the first-moment curve
   E#bad(t) = N P_F(bad_t) + M P_M(bad_t),  bad_t = {1 <= |S_t| < N+M}.
   Chain: F' ~ Bin(N, 1-(1-sF/N)(1-sM/M)),  M' ~ Bin(M, sF/N), independent.   (no approximation)
   Dead (F'+M'==0) and full (F'==N,M'==M) are absorbing and are dropped; active = bad.
   Also records P(1 <= |S_s| <= b) for b in {10,100} (small-ball probabilities, Lemma W check).
   usage: python3 intuitionist_T016_mc_chain.py N r nsamples seed out.json
"""
import numpy as np, sys, json, math
N=int(sys.argv[1]); r=float(sys.argv[2]); n=int(float(sys.argv[3])); seed=int(sys.argv[4]); out=sys.argv[5]
M=max(1,int(round(r*N))); rng=np.random.default_rng(seed)
BS=(10,100)
res={}
for sex,(f0,m0) in (('F',(1,0)),('M',(0,1))):
    chunk=5_000_000; tot=n; hist={}; small={b:{} for b in BS}
    done=0; ci=0
    while done<tot:
        m=min(chunk,tot-done); done+=m; ci+=1
        sF=np.full(m,f0,np.int64); sM=np.full(m,m0,np.int64); t=0
        while len(sF)>0 and t<400:
            t+=1
            p=1-(1-sF/N)*(1-sM/M)
            F=rng.binomial(N,p); Mm=rng.binomial(M,sF/N)
            tot_=F+Mm; full=(F==N)&(Mm==M); act=(tot_>0)&~full
            hist[t]=hist.get(t,0)+int(act.sum())
            for b in BS:
                small[b][t]=small[b].get(t,0)+int(((tot_>=1)&(tot_<=b)).sum())
            sF=F[act]; sM=Mm[act]
    res[sex]={'hist':{int(k):v for k,v in hist.items()},'small':{b:{int(k):v for k,v in d.items()} for b,d in small.items()},'n':tot}
res['Nn']=N; res['Mn']=M; res['r']=r
json.dump(res,open(out,'w'))
# print E#bad
T=max(max(res['F']['hist']),max(res['M']['hist']))
print("N",N,"M",M,"n",n)
for t in range(1,T+1):
    pF=res['F']['hist'].get(t,0)/n; pM=res['M']['hist'].get(t,0)/n
    E=N*pF+M*pM
    if E>1e-3: print(t,"E#bad=%.4g"%E,"hitsF",res['F']['hist'].get(t,0),"hitsM",res['M']['hist'].get(t,0))
