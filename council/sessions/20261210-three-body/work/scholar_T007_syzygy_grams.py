# S3 x time-reversal symmetric local laws on the reduced cyclic SYZYGY word (alphabet L,M,R = which body in middle).
# Features = counts of cyclic syzygy k-grams up to relabelling (S3) and reversal. k=2: only ell_syz.
# k=3: two types xyx ("return": winding round a binary-collision puncture) and xyz ("transit").
import csv, numpy as np, itertools, sys
sys.path.insert(0,'.')
rows = list(csv.DictReader(open('data/liao2017_equal_mass.csv')))
T = np.array([float(r['Tstar']) for r in rows])
S = {'a':('R','M'),'A':('M','R'),'b':('L','M'),'B':('M','L')}
def syz(word):
    st=[]
    for s in (s for ch in word for s in S[ch]):
        if st and st[-1]==s: st.pop()
        else: st.append(s)
    while len(st)>1 and st[0]==st[-1]: st=st[1:-1]
    return ''.join(st)
Z = [syz(r['word']) for r in rows]
def canon(g):
    # pattern of a gram up to relabelling, and up to reversal
    def pat(s):
        m={}; return tuple(m.setdefault(c,len(m)) for c in s)
    return min(pat(g), pat(g[::-1]))
def feats(k):
    types = sorted({canon(''.join(p)) for p in itertools.product('LMR',repeat=k) if all(p[i]!=p[i+1] for i in range(k-1))})
    idx={t:i for i,t in enumerate(types)}; M=np.zeros((len(Z),len(types)))
    for j,z in enumerate(Z):
        zz=z*(k//len(z)+2)
        for i in range(len(z)): M[j,idx[canon(zz[i:i+k])]]+=1
    return types,M
rng=np.random.default_rng(0); perm=rng.permutation(len(Z)); folds=np.array_split(perm,5)
def cv(M):
    e=np.zeros(len(Z))
    for f in folds:
        tr=np.setdiff1d(perm,f); c=np.linalg.lstsq(M[tr],T[tr],rcond=None)[0]; e[f]=(M[f]@c-T[f])/T[f]
    return np.sqrt((e**2).mean()), np.abs(e).max()
for k in range(2,8):
    types,M=feats(k); keep=M.sum(0)>0; M=M[:,keep]; types=[t for t,kk in zip(types,keep) if kk]
    r,mx=cv(M); c=np.linalg.lstsq(M,T,rcond=None)[0]
    print(f'k={k}: {len(types)} symmetric types, CV rel RMS {r:.5f}, max {mx:.4f}')
    if k<=4: print('   coef per type:', {''.join('xyzw'[i] for i in t): round(v,4) for t,v in zip(types,c)}, ' rank', np.linalg.matrix_rank(M))
# fraction of 'returns'
types,M=feats(3)
print('types k=3', types); frac = M[:,0]/M.sum(1)
print('fraction of xyx 3-grams: min %.3f median %.3f max %.3f'%(frac.min(),np.median(frac),frac.max()))
ell=M.sum(1); print('ell_syz range', ell.min(), ell.max())
