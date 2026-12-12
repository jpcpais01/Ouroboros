# Exact two-type descendant chain vs full pedigree simulation (r=1).
# Claims tested: (i) E#CA(t) = N(pi^F_t+pi^M_t) exactly, (ii) CA(t) and "not bad"(t) monotone in t,
# (iii) P(T_MRCA<=t) <= E#CA(t), P(T_IAP>t) <= E#bad(t).
import numpy as np, sys
from scipy.stats import binom
N=int(sys.argv[1]); R=int(sys.argv[2]); TM=int(sys.argv[3])
S=N+1
# kernel: state (a,b) -> (F',M') independent binomials
def step(P):
    a=np.arange(S)[:,None]/N; b=np.arange(S)[None,:]/N
    pF=1-(1-a)*(1-b); pM=a*np.ones_like(b)
    out=np.zeros_like(P)
    k=np.arange(S)
    for i in range(S):
        for j in range(S):
            m=P[i,j]
            if m<1e-300: continue
            out+=m*np.outer(binom.pmf(k,N,pF[i,j]),binom.pmf(k,N,pM[i,j]))
    return out
def chain(a0,b0):
    P=np.zeros((S,S));P[a0,b0]=1
    res=[]
    for t in range(0,TM+1):
        res.append((P[N,N],1-P[N,N]-P[0,0]))
        P=step(P)
    return np.array(res)
cF=chain(1,0); cM=chain(0,1)
pi=N*(cF[:,0]+cM[:,0]); be=N*(cF[:,1]+cM[:,1])
# pedigree simulation
rng=np.random.default_rng(1)
ca=np.zeros(TM+1); bad=np.zeros(TM+1); cT=np.zeros(TM+1); iT=np.zeros(TM+1)
full=(1<<(2*N))-1
mono_viol=0
for rep in range(R):
    desc=[1<<i for i in range(2*N)]  # indices 0..N-1 females, N..2N-1 males, depth 0
    rec=[(sum(1 for d in desc if d==full), sum(1 for d in desc if d not in (0,full)))]
    for t in range(1,TM+1):
        new=[0]*(2*N)
        for c in range(2*N):
            m=rng.integers(N)
            new[m]|=desc[c]
            if c<N:
                f=N+rng.integers(N); new[f]|=desc[c]
        desc=new
        rec.append((sum(1 for d in desc if d==full), sum(1 for d in desc if d not in (0,full))))
    for t,(c,bd) in enumerate(rec):
        ca[t]+=c; bad[t]+=bd; cT[t]+= (c>0); iT[t]+=(bd>0)
    for t in range(TM):
        if rec[t][0]>0 and rec[t+1][0]==0: mono_viol+=1
        if rec[t][1]==0 and rec[t+1][1]>0 and t>0: mono_viol+=1
ca/=R;bad/=R;cT/=R;iT/=R
print("N",N,"reps",R,"monotonicity violations",mono_viol)
print("t  E#CA(sim) 2N*pi(exact)  P(T<=t)  | E#bad(sim) 2N*beta(exact) P(IAP>t)")
for t in range(TM+1):
    print(t, "%.4f %.4f %.4f | %.4f %.4f %.4f"%(ca[t],pi[t],cT[t],bad[t],be[t],iT[t]))
