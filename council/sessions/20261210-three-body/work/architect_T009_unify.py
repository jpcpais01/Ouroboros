# ARCHITECT T009 breakout: are the period laws of T002-T008 one law?  And is class I/II visible in the CF digits?
# Data: architect_Tidea_liao_orbits.txt (695 Li-Liao 2017 orbits: class ic v1 v2 T Tstar Lf word).
# Convention (Heretic T008, checked by integration there): a=e1 e3^-1, b=e2 e3^-1 on the theta graph.
import math, collections, random
import numpy as np
rows=[l.split() for l in open('architect_Tidea_liao_orbits.txt') if not l.startswith('#')]
E={'a':[1,3],'A':[3,1],'b':[2,3],'B':[3,2]}
def syz(w):
    s=[]
    for c in w:
        for x in E[c]:
            if s and s[-1]==x: s.pop()
            else: s.append(x)
    while len(s)>1 and s[0]==s[-1]: s=s[1:-1]   # cyclic reduction
    return s
def passturn(s):
    n=len(s); P=sum(s[i-1]!=s[(i+1)%n] for i in range(n)); return P,n-P
def LR(s):
    # letter of hemisphere visit i (between crossings i,i+1): delta_i*(-1)^i, delta=s_{i+1}-s_i mod 3 in {1,2}->{+1,-1}
    n=len(s); out=[]
    for i in range(n):
        d=(s[(i+1)%n]-s[i])%3; d=1 if d==1 else -1
        out.append(d*(-1)**i)
    return out
def digits(lr):
    n=len(lr)
    # rotate so that a run starts at index 0
    k=next(i for i in range(n) if lr[i]!=lr[i-1])
    lr=lr[k:]+lr[:k]; ds=[]; c=1
    for i in range(1,n):
        if lr[i]==lr[i-1]: c+=1
        else: ds.append(c); c=1
    ds.append(c); return ds, lr[0]
def prim_period(ds):
    n=len(ds)
    for d in range(1,n+1):
        if n%d==0 and ds==ds[d:]+ds[:d]: return d
def trace(ds,first):
    L=np.array([[1,1],[0,1]],dtype=object); R=np.array([[1,0],[1,1]],dtype=object)
    M=np.array([[1,0],[0,1]],dtype=object); cur=L if first==1 else R
    for a in ds:
        for _ in range(a): M=M.dot(cur)
        cur=R if cur is L else L
    return abs(M[0,0]+M[1,1])
data=[]
chk=collections.Counter()
for cl,ic,v1,v2,T,Ts,Lf,w in rows:
    s=syz(w); P,R=passturn(s); lr=LR(s); ds,f=digits(lr)
    chk['n_s even']+= len(s)%2==0
    chk['#digits == P']+= len(ds)==P
    chk['sum digits == n_s']+= sum(ds)==len(s)
    chk['turns == sum(a-1)']+= R==sum(a-1 for a in ds)
    chk['Lf == n_s - m3']+= int(Lf)==len(s)-s.count(3)
    tr=trace(ds,f); ell=2*math.acosh(tr/2)
    data.append(dict(cl=cl,Ts=float(Ts),Lf=int(Lf),ns=len(s),P=P,R=R,ds=ds,pp=prim_period(ds),ell=ell,w=w))
print('combinatorial identities on',len(data),'orbits:',dict(chk))
# ---- class I/II vs parity of the primitive CF period
ct=collections.Counter((d['cl'], 'odd' if d['pp']%2 else 'even') for d in data)
print('primitive CF period parity by class:',sorted(ct.items()))
print('digit values:',collections.Counter(a for d in data for a in d['ds']))
# ---- fits with 10-fold CV, no intercept
y=np.array([d['Ts'] for d in data])
def cv(X,folds=10,seed=0):
    idx=list(range(len(y))); random.Random(seed).shuffle(idx); err=np.zeros(len(y))
    for k in range(folds):
        te=idx[k::folds]; tr=[i for i in idx if i not in set(te)]
        c,*_=np.linalg.lstsq(X[tr],y[tr],rcond=None); err[te]=X[te]@c-y[te]
    c,*_=np.linalg.lstsq(X,y,rcond=None)
    return c, np.sqrt(np.mean((err/y)**2)), np.max(np.abs(err/y))
col=lambda f: np.array([[f(d)] if not isinstance(f(d),list) else f(d) for d in data],dtype=float)
maxa=max(a for d in data for a in d['ds'])
models={
 'c*Lf':col(lambda d:d['Lf']),
 'c*n_s (=sum a_i)':col(lambda d:d['ns']),
 'kappa*ell_hyp (modular)':col(lambda d:d['ell']),
 'alpha*P+beta*R (pass/turn)':col(lambda d:[d['P'],d['R']]),
 'free digit costs c(a)':col(lambda d:[sum(1 for a in d['ds'] if a==k) for k in range(1,maxa+1)]),
 'digit-pair costs c(a_i,a_i+1)':None,
}
pairs=sorted({(min(a,b),max(a,b)) for d in data for a,b in zip(d['ds'],d['ds'][1:]+d['ds'][:1])})
models['digit-pair costs c(a_i,a_i+1)']=np.array([[sum(1 for a,b in zip(d['ds'],d['ds'][1:]+d['ds'][:1]) if (min(a,b),max(a,b))==p) for p in pairs] for d in data],dtype=float)
for nm,X in models.items():
    keep=X.any(axis=0); X=X[:,keep]
    c,r,mx=cv(X); print(f'{nm:34s} params={X.shape[1]:2d} coef={np.round(c,4)}  CV rel rms={100*r:.2f}%  max={100*mx:.1f}%')
# ---- per-digit hyperbolic costs vs Newtonian: for long words ell ~ sum over digits; ratio of slopes
X=models['alpha*P+beta*R (pass/turn)']; ch,*_=np.linalg.lstsq(X,np.array([d['ell'] for d in data]),rcond=None)
print('ell_hyp ~ a*P+b*R:',np.round(ch,4),'ratio pass/turn hyp',round(ch[0]/ch[1],3))
cN,*_=np.linalg.lstsq(X,y,rcond=None); print('Newton pass/turn ratio',round(cN[0]/cN[1],3))
# worst residuals of the pass/turn law
res=sorted(((X[i]@cN-y[i])/y[i],data[i]['cl'],data[i]['ns'],data[i]['ds']) for i in range(len(y)))
print('most negative:',[(round(r,3),c,n) for r,c,n,_ in res[:3]]); print('most positive:',[(round(r,3),c,n,dd if len(dd)<12 else '...') for r,c,n,dd in res[-4:]])
# ---- time-reversal (reversor) => digit necklace is reversal-symmetric (reciprocal); check all
def neck_eq(a,b): return len(a)==len(b) and any(a==b[k:]+b[:k] for k in range(len(b)))
print('digit necklace reversal-symmetric:',collections.Counter((d['cl'],neck_eq(d['ds'],d['ds'][::-1])) for d in data))
# ---- odd primitive period <=> A or B (extra half-period word symmetry); per subclass letters
print('odd primitive period by A/B/C:',collections.Counter((d['cl'].split('.')[1],d['pp']%2) for d in data))
