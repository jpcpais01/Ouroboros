# Max number of rows carrying a mirror-symmetric pair (x, n-1-x), no three collinear, <=2 per column.
import sys, math, time
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
sys.path.insert(0,'.')
from intuitionist_open_symsat import lines
def feasible(n,r):
    pool=IDPool(); v=lambda x,y: pool.id((x,y)); S=Glucose4()
    for x in range(n):
        for y in range(n): v(x,y)
    m=n-1
    for x in range(n):
        for y in range(n): S.add_clause([-v(x,y),v(m-x,y)])
    def add(enc):
        for c in enc.clauses: S.add_clause(c)
    for i in range(n):
        add(CardEnc.atmost([v(i,j) for j in range(n)],2,vpool=pool,encoding=EncType.seqcounter))
        add(CardEnc.atmost([v(j,i) for j in range(n)],2,vpool=pool,encoding=EncType.seqcounter))
    for L in lines(n):
        if L[0][0]==L[1][0] or L[0][1]==L[1][1]: continue
        add(CardEnc.atmost([v(*p) for p in L],2,vpool=pool,encoding=EncType.seqcounter))
    left=[v(x,y) for x in range(n//2) for y in range(n)]
    add(CardEnc.atleast(left,r,vpool=pool,encoding=EncType.seqcounter))
    return S.solve()
for n in range(int(sys.argv[1]),int(sys.argv[2])+1,2):
    r=n//2
    t=time.time()
    while r<=n and feasible(n,r+1): r+=1
    print(n,'max rows with centered pair:',r,f'({r/n:.3f} n)',f'{time.time()-t:.1f}s',flush=True)
