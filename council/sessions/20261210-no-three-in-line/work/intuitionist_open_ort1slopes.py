# ort1 (mirror x->n-1-x) with rows/cols exactly 2 but only lines whose primitive direction (a,b) has max(|a|,|b|)<=H.
# Which height H already kills ort1?  usage: python3 this.py H n_from n_to
import sys, time
sys.path.insert(0,'.')
from intuitionist_open_symsat import lines
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def run(n,H):
    pool=IDPool(); v=lambda x,y: pool.id((x,y)); S=Glucose4()
    for x in range(n):
        for y in range(n): v(x,y)
    for x in range(n):
        for y in range(n): S.add_clause([-v(x,y),v(n-1-x,y)])
    def add(e):
        for c in e.clauses: S.add_clause(c)
    for i in range(n):
        add(CardEnc.equals([v(i,j) for j in range(n)],2,vpool=pool,encoding=EncType.seqcounter))
        add(CardEnc.equals([v(j,i) for j in range(n)],2,vpool=pool,encoding=EncType.seqcounter))
    for L in lines(n):
        a=L[1][0]-L[0][0]; b=L[1][1]-L[0][1]
        if a==0 or b==0 or max(abs(a),abs(b))>H: continue
        add(CardEnc.atmost([v(*p) for p in L],2,vpool=pool,encoding=EncType.seqcounter))
    return S.solve()
H=int(sys.argv[1])
for n in range(int(sys.argv[2]),int(sys.argv[3])+1,2):
    t=time.time(); print('H',H,'n',n,'SAT' if run(n,H) else 'UNSAT',f'{time.time()-t:.1f}s',flush=True)
