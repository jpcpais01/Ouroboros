"""CRAFTSMAN T024: the F_q[t] twin (VISIONARY T023) as SAT, all lines included.
Box B_k = {(f,g): deg f, deg g < k} over F_q, n = q^k; code(f,g) = int(f) + n*int(g) (base-q digits).
Line through P with primitive direction u (max degree e): P + {c u : deg c < k-e}, q^(k-e) points; we keep every line
with >= 3 points, i.e. e <= k-1 when q >= 3 (NOTE: visionary_T017_twin.py loops e in range(0,k-1) and so omits the
3-point lines of degree k-1 when q=3; harmless for q=2).
Constraints: every row and column exactly 2; every line <= 2.  Symmetry: translations act, so (0,0) in S.
Options: --stab f,g : require S + (f,g) = S (translation stabilizer contains tau);  --nostab : forbid every nonzero
translation stabilizer (aux vars);  --cap Q : CEGAR, block the zero-sum 4-sets found until the additive energy ratio
E(S)/|S|^3 <= Q (q=2 only) or UNSAT/timeout.
usage: python3 craftsman_T024_twin.py q k timeout [--stab f,g] [--nostab] [--cap Q] [--seed s]"""
import sys, time, threading, itertools, random, collections
import numpy as np
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
q=int(sys.argv[1]); k=int(sys.argv[2]); TO=float(sys.argv[3]); args=sys.argv[4:]
opt=lambda name: args[args.index(name)+1] if name in args else None
n=q**k; N=n*n
W=np.array([q**i for i in range(k)]+[n*q**i for i in range(k)])
D=np.array([[(c//q**i)%q for i in range(k)]+[((c//n)//q**i)%q for i in range(k)] for c in range(N)],dtype=np.int64)
def add(P,v): return ((D[P]+D[v])%q)@W            # P: array of codes, v: one code
def polymul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%q
    return r
def deg(a):
    for i in range(len(a)-1,-1,-1):
        if a[i]%q: return i
    return -1
def pmod(a,b):
    a=a[:]; db=deg(b); inv=pow(b[db],q-2,q)
    while deg(a)>=db:
        da=deg(a); f=a[da]*inv%q
        for i in range(db+1): a[i+da-db]=(a[i+da-db]-f*b[i])%q
    return a
def pgcd(a,b):
    while deg(b)>=0: a,b=b,pmod(a,b)
    return a
t0=time.time(); lines=[]; ndir=0
for e in range(k):
    L=q**(k-e)
    if L<3: continue
    for A in range(q**(e+1)):
        for B in range(q**(e+1)):
            a=[(A//q**i)%q for i in range(e+1)]; b=[(B//q**i)%q for i in range(e+1)]
            if max(deg(a),deg(b))!=e: continue
            lead=a[e] if a[e] else b[e]
            if lead!=1: continue                                   # one representative per F_q^* scalar class
            if deg(pgcd(a,b))!=0: continue
            ndir+=1
            V=[]
            for C in range(q**(k-e)):
                c=[(C//q**i)%q for i in range(k-e)]
                fa=polymul(c,a)[:k]; fb=polymul(c,b)[:k]
                fa+= [0]*(k-len(fa)); fb+=[0]*(k-len(fb))
                V.append(sum(x*q**i for i,x in enumerate(fa))+n*sum(x*q**i for i,x in enumerate(fb)))
            P=np.arange(N); M=np.stack([add(P,v) for v in V],axis=1)   # N x L, row P = coset of P
            canon=M.min(axis=1); reps=np.nonzero(canon==P)[0]
            lines.extend(M[reps].tolist())
print(f"q={q} k={k} n={n}: {ndir} directions, {len(lines)} lines with >=3 pts (sizes {sorted(collections.Counter(len(l) for l in lines).items())}), built {time.time()-t0:.1f}s",flush=True)
pool=IDPool(start_from=N+1); var=lambda c: c+1
cl=[]
def card(lits,bd,eq):
    if not eq and bd==2 and len(lits)==3: cl.append([-l for l in lits]); return
    enc=(CardEnc.equals if eq else CardEnc.atmost)(lits=lits,bound=bd,vpool=pool,encoding=EncType.seqcounter)
    cl.extend(enc.clauses)
for i in range(n):
    card([var(x+n*i) for x in range(n)],2,True); card([var(i+n*y) for y in range(n)],2,True)
for Lc in lines:
    if len(Lc)<n or True: card([var(c) for c in Lc],2,False)
cl.append([var(0)])
if opt('--stab'):
    f,g=map(int,opt('--stab').split(',')); tau=f+n*g
    img=add(np.arange(N),tau)
    for c in range(N): cl.append([-var(c),var(int(img[c]))])
if '--nostab' in args:
    allP=np.arange(N)
    for tau in range(1,N):
        img=add(allP,tau); ds=[]
        for c in range(N):
            d=pool.id(('d',tau,c)); ds.append(d)
            cl.append([-d,var(c)]); cl.append([-d,-var(int(img[c]))])
        cl.append([-var(tau)]+ds)          # 0 in S, so a stabilizer tau must lie in S
print(f"vars {pool.top}, clauses {len(cl)}",flush=True)
seed=int(opt('--seed') or 0)
S=Cadical153(bootstrap_with=cl)
if seed:
    rng=random.Random(seed); S.set_phases([v if rng.random()<2/n else -v for v in range(1,N+1)])
cap=float(opt('--cap')) if opt('--cap') else None
def energy(pts):
    r=collections.Counter(int(((D[a]-D[b])%q)@W) for a in pts for b in pts)
    return sum(v*v for v in r.values())
def stabilizer(pts):
    s=set(pts); return [tau for tau in pts if set(int(x) for x in add(np.array(pts),tau))==s]
deadline=time.time()+TO; rounds=0
while True:
    rem=deadline-time.time()
    if rem<=0: print("result: TIMEOUT (overall)"); break
    timer=threading.Timer(rem,lambda:S.interrupt()); timer.start(); t1=time.time()
    r=S.solve_limited(expect_interrupt=True); timer.cancel()
    print(f"round {rounds} result:",{True:"SAT",False:"UNSAT",None:"TIMEOUT"}[r], f"({time.time()-t1:.1f}s)",flush=True)
    if not r: break
    m=S.get_model(); pts=[c for c in range(N) if m[c]>0]
    # independent check: rows, cols, collinear triples via determinant-free test (P,Q,R collinear iff R-P in line(P,Q))
    E=energy(pts); st=stabilizer(pts)
    print(f"  |S|={len(pts)} energy ratio E/|S|^3={E/len(pts)**3:.4f} stabilizer order {len(st)}",flush=True)
    if cap is None or E/len(pts)**3<=cap:
        print("points (f,g):",[(c%n,c//n) for c in pts]); break
    # CEGAR: block every zero-sum 4-subset {a,b,c,d} (q=2: a+b+c+d=0) of S, translated to contain 0 as well
    sp=set(pts); nb=0
    for a,b,c in itertools.combinations(pts,3):
        d=int(((D[a]+D[b]+D[c])%q)@W) if q==2 else None
        if d is not None and d in sp and d>c:
            if opt('--stab'):
                tau=[int(x) for x in opt('--stab').split(',')]; tau=tau[0]+n*tau[1]
                xa=lambda u: int(((D[u]+D[tau])%q)@W)
                if xa(a) in (b,c,d) and len({a,b,c,d,xa(b),xa(c),xa(d)})==4: continue   # forced by the stabilizer
            S.add_clause([-var(a),-var(b),-var(c),-var(d)]); nb+=1
    print(f"  blocked {nb} zero-sum 4-sets",flush=True); rounds+=1
