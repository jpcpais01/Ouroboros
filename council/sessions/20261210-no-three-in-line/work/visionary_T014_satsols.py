# VISIONARY T014: a few (non-uniform!) SAT solutions for larger n, no symmetry imposed,
# diversified by fixing the two points of row 0 at random allowed positions.
# usage: python3 visionary_T014_satsols.py n count timeout [sym: iden|rot2|rot4]  -> writes /tmp/vis/sat_<n>.npy (k,2n,2)
import sys, random, time, threading, numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0])
from intuitionist_open_symsat import lines, syms
from pysat.solvers import Glucose4 as Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
n=int(sys.argv[1]); K=int(sys.argv[2]); TO=float(sys.argv[3]); SYM=sys.argv[4] if len(sys.argv)>4 else 'iden'
random.seed(n)
pool=IDPool(); v=lambda x,y: pool.id((x,y))
cl=[]
for x in range(n):
    for y in range(n): v(x,y)
def card(lits,k,eq):
    enc=(CardEnc.equals if eq else CardEnc.atmost)(lits=lits,bound=k,vpool=pool,encoding=EncType.seqcounter)
    cl.extend(enc.clauses)
for i in range(n):
    card([v(i,j) for j in range(n)],2,True); card([v(j,i) for j in range(n)],2,True)
for f in syms(SYM,n):
    for x in range(n):
        for y in range(n):
            X,Y=f(x,y); cl.append([-v(x,y),v(X,Y)])
for L in lines(n):
    if L[0][0]==L[1][0] or L[0][1]==L[1][1]: continue
    card([v(*p) for p in L],2,False)
out=[]
tries=0
while len(out)<K and tries<4*K:
    tries+=1
    S=Cadical153(bootstrap_with=cl)
    # random assumptions: two points in row 0 and two in row n//2
    xs=random.sample(range(n),2); xs2=random.sample(range(n),2)
    ass=[v(xs[0],0)]
    timer=threading.Timer(TO,lambda:S.interrupt()); timer.start()
    r=S.solve_limited(assumptions=ass,expect_interrupt=True); timer.cancel()
    if r:
        m=set(S.get_model())
        pts=sorted([(x,y) for x in range(n) for y in range(n) if v(x,y) in m],key=lambda p:(p[1],p[0]))
        assert len(pts)==2*n; out.append(pts)
    print(n,tries,r,len(out),flush=True)
    S.delete()
    np.save(f"/tmp/vis/sat_{SYM}_{n}.npy",np.array(out,dtype=np.int16))
