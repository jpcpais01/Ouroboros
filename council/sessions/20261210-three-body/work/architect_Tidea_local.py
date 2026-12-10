# ARCHITECT idea round: is T* a LOCAL ADDITIVE functional of the cyclic word?  T* ~ sum_i phi(w_i..w_{i+k-1})
# features: counts of cyclic length-k windows, merged under the 8-element word-symmetry group <tau, swap, reversal-inverse>
# evaluated by 10-fold cross-validation on the 695 Li-Liao orbits.
import numpy as np, itertools, collections
rows=[l.split() for l in open('architect_Tidea_liao_orbits.txt') if not l.startswith('#')]
Ts=np.array([float(r[5]) for r in rows]); W=[r[7] for r in rows]
inv={'a':'A','A':'a','b':'B','B':'b'}
tau={'a':'A','A':'a','b':'B','B':'b'}; sw={'a':'b','b':'a','A':'B','B':'A'}
def ap(m,u): return ''.join(m[c] for c in u)
def rv(u): return ''.join(inv[c] for c in reversed(u))   # reverse-inverse = path traversed backwards
def orbit(u):
    out=set()
    for m in [None,tau,sw,'ts']:
        v=u if m is None else (ap(tau,ap(sw,u)) if m=='ts' else ap(m,u))
        out.add(v); out.add(rv(v))
    return min(out)
def feats(k,merge=True):
    keys={}; X=[]
    for w in W:
        ww=w+w[:k-1]; c=collections.Counter()
        for i in range(len(w)):
            u=ww[i:i+k]; c[orbit(u) if merge else u]+=1
        X.append(c)
    allk=sorted(set().union(*X)); return np.array([[c[x] for x in allk] for c in X],float),allk
rng=np.random.default_rng(0); idx=rng.permutation(len(W)); folds=np.array_split(idx,10)
for k in range(1,8):
    X,keys=feats(k)
    pred=np.zeros_like(Ts)
    for f in folds:
        tr=np.setdiff1d(idx,f); c,*_=np.linalg.lstsq(X[tr],Ts[tr],rcond=1e-10); pred[f]=X[f]@c
    r=Ts-pred
    c,*_=np.linalg.lstsq(X,Ts,rcond=1e-10); rin=Ts-X@c
    print(f'k={k}: {len(keys):4d} window classes | in-sample rms {np.sqrt(np.mean(rin**2)):.4f} | 10-fold CV rms {np.sqrt(np.mean(r**2)):.4f}  CV max|res| {np.max(abs(r)):.3f}  CV rel rms {np.sqrt(np.mean((r/Ts)**2)):.5f}')
    if k<=3: print('   ', {kk:round(v,4) for kk,v in zip(keys,c)})

print('\nridge (penalty lam on coefficients relative to the mean per-letter cost), 10-fold CV:')
for k in [2,4,6,8]:
    X,keys=feats(k)
    for lam in [0.1,1,10]:
        pred=np.zeros_like(Ts)
        for f in folds:
            tr=np.setdiff1d(idx,f); base=2.46
            A=X[tr].T@X[tr]+lam*np.eye(X.shape[1]); c=base+np.linalg.solve(A,X[tr].T@(Ts[tr]-X[tr].sum(1)*base)); pred[f]=X[f]@c
        r=Ts-pred
        print(f'k={k} lam={lam}: {len(keys)} classes, CV rms {np.sqrt(np.mean(r**2)):.4f}, CV rel rms {np.sqrt(np.mean((r/Ts)**2)):.5f}, max {np.max(abs(r)):.3f}')
