# Two-constant law T* ~ alpha*n_ret + beta*n_tr on the reduced cyclic syzygy word:
# n_ret = #cyclic 3-grams xyx (return), n_tr = #xyz (transit). Stability of (alpha,beta) across classes,
# intercept test, and residual table. Data: data/liao2017_equal_mass.csv (Li-Liao 2017, 695 orbits).
import csv, numpy as np
rows=list(csv.DictReader(open('data/liao2017_equal_mass.csv')))
S={'a':('R','M'),'A':('M','R'),'b':('L','M'),'B':('M','L')}
def syz(word):
    st=[]
    for s in (s for ch in word for s in S[ch]):
        if st and st[-1]==s: st.pop()
        else: st.append(s)
    while len(st)>1 and st[0]==st[-1]: st=st[1:-1]
    return ''.join(st)
T=np.array([float(r['Tstar']) for r in rows]); cls=np.array([r['cls'] for r in rows])
nr=[];nt=[]
for r in rows:
    z=syz(r['word']); L=len(z); k=sum(z[i]==z[(i+2)%L] for i in range(L)); nr.append(k); nt.append(L-k)
nr=np.array(nr,float); nt=np.array(nt,float)
M=np.vstack([nr,nt]).T
c=np.linalg.lstsq(M,T,rcond=None)[0]; e=(M@c-T)/T
print('all: alpha=%.4f beta=%.4f  rel RMS %.4f  |rel|>2%%: %d of %d'%(c[0],c[1],np.sqrt((e**2).mean()),(abs(e)>0.02).sum(),len(T)))
c3=np.linalg.lstsq(np.vstack([nr,nt,np.ones_like(nr)]).T,T,rcond=None)[0]; print('with intercept: alpha=%.4f beta=%.4f intercept=%.3f'%tuple(c3))
for cl in sorted(set(cls)):
    m=cls==cl
    if m.sum()>=10:
        cc=np.linalg.lstsq(M[m],T[m],rcond=None)[0]; ee=(M[m]@cc-T[m])/T[m]
        print(f'{cl}: n={m.sum():3d} alpha={cc[0]:.4f} beta={cc[1]:.4f} rel RMS {np.sqrt((ee**2).mean()):.4f}')
# split by length halves (does the law extrapolate?)
L=nr+nt; m=L<np.median(L); cc=np.linalg.lstsq(M[m],T[m],rcond=None)[0]; ee=(M[~m]@cc-T[~m])/T[~m]
print('train on short half -> alpha=%.4f beta=%.4f; error on long half rel RMS %.4f'%(cc[0],cc[1],np.sqrt((ee**2).mean())))
i8=[i for i,r in enumerate(rows) if r['cls']=='I.A' and r['n']=='1'][0]
print('figure-eight: T*=%.3f law %.3f'%(T[i8],M[i8]@c))
idx=np.argsort(-abs(e))[:8]
for i in idx: print('outlier',rows[i]['cls'],rows[i]['n'],'T*',T[i],'n_ret',nr[i],'n_tr',nt[i],'rel err %.3f'%e[i])
