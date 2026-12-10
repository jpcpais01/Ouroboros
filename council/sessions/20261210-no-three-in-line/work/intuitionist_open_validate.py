# Validate the SAT encoding: (1) unrestricted class is SAT for n=8..14; (2) extract the ort1 solutions for n=8,10
# and re-check no-three-in-line by brute force over all triples, plus the folded triangle criterion.
import sys, itertools
sys.path.insert(0,'.')
from intuitionist_open_symsat import solve, lines, syms
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def model(name,n):
    pool=IDPool(); v=lambda x,y: pool.id((x,y)); S=Glucose4()
    for x in range(n):
        for y in range(n): v(x,y)
    for f in syms(name,n):
        for x in range(n):
            for y in range(n): S.add_clause([-v(x,y),v(*f(x,y))])
    def add(e):
        for c in e.clauses: S.add_clause(c)
    for i in range(n):
        add(CardEnc.equals([v(i,j) for j in range(n)],2,vpool=pool,encoding=EncType.seqcounter))
        add(CardEnc.equals([v(j,i) for j in range(n)],2,vpool=pool,encoding=EncType.seqcounter))
    for L in lines(n):
        if L[0][0]==L[1][0] or L[0][1]==L[1][1]: continue
        add(CardEnc.atmost([v(*p) for p in L],2,vpool=pool,encoding=EncType.seqcounter))
    if not S.solve(): return None
    m=set(S.get_model()); return [(x,y) for x in range(n) for y in range(n) if v(x,y) in m]
def col(p,q,r): return (q[0]-p[0])*(r[1]-p[1])==(r[0]-p[0])*(q[1]-p[1])
for n in range(8,15):
    P=model('iden',n); ok=P and len(P)==2*n and not any(col(*t) for t in itertools.combinations(P,3))
    print('iden',n,'found valid 2n config' if ok else 'PROBLEM')
for n in (8,10):
    P=model('ort1',n); ok=len(P)==2*n and not any(col(*t) for t in itertools.combinations(P,3))
    w={y:abs(2*x-(n-1)) for (x,y) in P}
    print('ort1',n,'valid' if ok else 'PROBLEM','rows->w:',[w[y] for y in range(n)])
    # folded triangle criterion on random fake data cross-check
    tri=lambda a,b,c: b==a+c or a==b+c or c==a+b
    bad=any(tri(w[a]*(c-b),w[b]*(c-a),w[c]*(b-a)) for a,b,c in itertools.combinations(range(n),3))
    print('   folded criterion says collinear triple exists:',bad)
# cross-check the criterion against brute force on random symmetric (not necessarily valid) row assignments
import random
for trial in range(2000):
    n=2*random.randint(3,8); ws=[random.choice(range(1,n,2)) for _ in range(n)]
    P=[((n-1+s*ws[y])//2,y) for y in range(n) for s in (1,-1)]
    brute=any(col(*t) for t in itertools.combinations(P,3) if len({t[0][1],t[1][1],t[2][1]})==3)
    crit=any(tri(ws[a]*(c-b),ws[b]*(c-a),ws[c]*(b-a)) for a,b,c in itertools.combinations(range(n),3))
    assert brute==crit
print('folded triangle criterion == brute force on 2000 random symmetric row assignments')
