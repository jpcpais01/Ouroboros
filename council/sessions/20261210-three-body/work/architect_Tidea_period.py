# ARCHITECT idea round: which word statistic best predicts T* = T|E|^{3/2}?  (Li-Liao 2017 data, 695 orbits)
import numpy as np, re, mpmath as mp
rows=[l.split() for l in open('architect_Tidea_liao_orbits.txt') if not l.startswith('#')]
Ts=np.array([float(r[5]) for r in rows]); L=np.array([int(r[6]) for r in rows]); W=[r[7] for r in rows]
cls=[r[0] for r in rows]
def fit(X,y,name):
    X=np.column_stack(X); c,res,rk,sv=np.linalg.lstsq(X,y,rcond=None); r=y-X@c
    print(f'{name:40s} coef={np.round(c,4)}  rms={np.sqrt(np.mean(r**2)):.3f}  max|res|={np.max(abs(r)):.2f}  rel rms={np.sqrt(np.mean((r/y)**2)):.4f}')
    return r
one=np.ones_like(Ts)
fit([L],Ts,'T*=c L')
fit([one,L],Ts,'T*=c0+c L')
# syllable decomposition
def syl(w): return [len(m.group()) for m in re.finditer(r'[aA]+|[bB]+',w+w[0])][:-1] if False else [len(m.group()) for m in re.finditer(r'[aA]+|[bB]+',w)]
nsyl=np.array([len(syl(w)) for w in W]); rep=L-nsyl
fit([nsyl,rep],Ts,'T*=x #syllables + y #repeats')
# sign changes: within alternating word, letter pairs like 'ab' (same case) vs 'aB' (case change)
def pairs(w):
    ww=w+w[0]; s=sum(1 for i in range(len(w)) if ww[i].isupper()==ww[i+1].isupper()); return s
same=np.array([pairs(w) for w in W]); diff=L-same
fit([same,diff],Ts,'T*=x #samecase + y #casechange')
fit([same,diff,rep],Ts,'T*=x same + y change + z repeat')
mp.mp.dps=30
def hyp(w,B):
    M={'a':mp.matrix([[1,2],[0,1]]),'A':mp.matrix([[1,-2],[0,1]]),'b':B,'B':mp.inverse(B)}
    P=mp.eye(2)
    for c in w: P=P*M[c]
    t=abs(P[0,0]+P[1,1]); return float(2*mp.acosh(t/2)) if t>2 else 0.0
for nm,B in [('B=[[1,0],[-2,1]] (ab parabolic)',mp.matrix([[1,0],[-2,1]])),('B=[[1,0],[2,1]] (aB parabolic)',mp.matrix([[1,0],[2,1]]))]:
    H=np.array([hyp(w,B) for w in W])
    fit([H],Ts,'T*=c hyp '+nm); fit([one,H],Ts,'T*=c0+c hyp '+nm)
    fit([L,H],Ts,'T*=x L + y hyp '+nm)
print('ratio T*/L by class:')
for c in sorted(set(cls)):
    m=np.array([x==c for x in cls]); print(c, m.sum(), np.round(np.mean(Ts[m]/L[m]),4), np.round(np.std(Ts[m]/L[m]),4))
