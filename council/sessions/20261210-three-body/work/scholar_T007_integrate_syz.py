# Direct check of the word-to-syzygy map: integrate Li-Liao orbits over one period, record the reduced cyclic
# syzygy sequence (which body is in the middle at each collinearity), compare with the word->syzygy map.
import csv, numpy as np, sys
from scipy.integrate import solve_ivp
rows = list(csv.DictReader(open('data/liao2017_equal_mass.csv')))
S = {'a':('R','M'),'A':('M','R'),'b':('L','M'),'B':('M','L')}
def syzw(word):
    st=[]
    for s in (s for ch in word for s in S[ch]):
        if st and st[-1]==s: st.pop()
        else: st.append(s)
    while len(st)>1 and st[0]==st[-1]: st=st[1:-1]
    return ''.join(st)
def f(t,y):
    q=y[:6].reshape(3,2); a=np.zeros((3,2))
    for i in range(3):
        for j in range(3):
            if i!=j:
                d=q[j]-q[i]; a[i]+=d/np.linalg.norm(d)**3
    return np.concatenate([y[6:],a.ravel()])
def area(t,y):
    q=y[:6].reshape(3,2); u=q[1]-q[0]; v=q[2]-q[0]; return u[0]*v[1]-u[1]*v[0]
def middle(y):
    q=y[:6].reshape(3,2); c=q.mean(0); d=q-c
    # direction of the line
    e=d[np.argmax(np.linalg.norm(d,axis=1))]; e=e/np.linalg.norm(e); s=d@e
    return int(np.argsort(s)[1])+1
def reduce_cyc(seq):
    st=[]
    for s in seq:
        if st and st[-1]==s: st.pop()
        else: st.append(s)
    while len(st)>1 and st[0]==st[-1]: st=st[1:-1]
    return st
def canon_pattern(seq):
    # compare up to relabelling, rotation and reversal: use pattern of all rotations
    best=None
    for s in (seq, seq[::-1]):
        for r in range(len(s)):
            t=s[r:]+s[:r]; m={}; p=tuple(m.setdefault(c,len(m)) for c in t)
            best=p if best is None or p<best else best
    return best
N=int(sys.argv[1]) if len(sys.argv)>1 else 40
ok=bad=0; raw_counts=[]
sel=sorted(rows,key=lambda r: float(r['T']))[:N]
for r in sel:
    v1,v2,T=float(r['v1']),float(r['v2']),float(r['T'])
    y0=np.array([-1,0,1,0,0,0, v1,v2,v1,v2,-2*v1,-2*v2],float)
    area.terminal=False
    t0=1e-6*T
    sol=solve_ivp(f,(0,T),y0,method='DOP853',rtol=1e-13,atol=1e-13,events=area,dense_output=True)
    ts=list(sol.t_events[0]); ys=list(sol.y_events[0])
    # drop the t~0 event, use the one near T as the start collinearity
    ev=[(t,y) for t,y in zip(ts,ys) if t0<t<T*(1-1e-7)]
    seq=[middle(y0)]+[middle(y) for t,y in ev]  # t=0 is a syzygy (body 3 in the middle)
    raw=len(seq); red=reduce_cyc(seq); w=syzw(r['word'])
    match = (len(red)==len(w)) and canon_pattern(red)==canon_pattern(list(w))
    ok+=match; bad+= (not match); raw_counts.append(raw)
    err=np.linalg.norm(sol.y[:,-1]-y0)
    print(f"{r['cls']}_{r['n']:>3} T={T:8.3f} Lf={r['Lf']:>3} raw_syz={raw:4d} reduced={len(red):4d} word->syz={len(w):4d} match={match} return_err={err:.1e}")
print('match',ok,'mismatch',bad)
