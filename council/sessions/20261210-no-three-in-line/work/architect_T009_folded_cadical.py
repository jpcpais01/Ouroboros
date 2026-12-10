# Folded ort1 model: row y -> odd w_y in {1,..,n-1}, each value used by exactly 2 rows.
# For rows y1<y2<y3: A=w1(y3-y2), B=w2(y3-y1), C=w3(y2-y1).
#  mode 'same'  : forbid B=A+C only      (three points on one side of the mirror)
#  mode 'cross' : forbid A=B+C or C=A+B  (triples using both sides)
#  mode 'all'   : forbid all (= true ort1 problem)
import sys, itertools, time
from pysat.solvers import Cadical195 as Glucose4
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def run(n,mode):
    k=n//2; W=[2*j+1 for j in range(k)]
    pool=IDPool(); z=lambda y,j: pool.id((y,j)); S=Glucose4()
    for y in range(n):
        for j in range(k): z(y,j)
    def add(e):
        for c in e.clauses: S.add_clause(c)
    for y in range(n): add(CardEnc.equals([z(y,j) for j in range(k)],1,vpool=pool,encoding=EncType.seqcounter))
    for j in range(k): add(CardEnc.equals([z(y,j) for y in range(n)],2,vpool=pool,encoding=EncType.seqcounter))
    for y1,y2,y3 in itertools.combinations(range(n),3):
        p,q=y2-y1,y3-y2
        for j1 in range(k):
            for j3 in range(k):
                A=W[j1]*q; C=W[j3]*p
                cands=[]
                if mode in('same','all'): cands.append(A+C)
                if mode in('cross','all'): cands.append(abs(A-C))
                for t in cands:
                    if t%(p+q)==0:
                        w2=t//(p+q)
                        if w2%2==1 and w2<=n-1: S.add_clause([-z(y1,j1),-z(y2,(w2-1)//2),-z(y3,j3)])
    return S.solve()
mode=sys.argv[1]
for n in range(int(sys.argv[2]),int(sys.argv[3])+1,2):
    t=time.time(); print(mode,n,'SAT' if run(n,mode) else 'UNSAT',f'{time.time()-t:.1f}s',flush=True)
