# SAT search for 2n no-three-in-line configurations with an imposed symmetry.
# usage: python3 intuitionist_open_symsat.py SYM n_from n_to [timeout_s]
# SYM in: iden, ort1 (x->n-1-x), ort2, rot2, rot4, dia1 (x<->y), dia2, full
import sys, math, time, threading
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def lines(n):
    seen=set(); out=[]
    pts=[(x,y) for x in range(n) for y in range(n)]
    for a in range(0,n):
        for b in range(-(n-1),n):
            if math.gcd(a,b)!=1: continue
            if a==0 and b!=1: continue
            # direction (a,b); start points: p such that p-(a,b) not in grid
            for (x,y) in pts:
                if 0<=x-a<n and 0<=y-b<n: continue
                L=[]; X,Y=x,y
                while 0<=X<n and 0<=Y<n:
                    L.append((X,Y)); X+=a; Y+=b
                if len(L)>=3: out.append(L)
    return out

def syms(name,n):
    m=n-1
    g={'id':lambda x,y:(x,y),'v':lambda x,y:(m-x,y),'h':lambda x,y:(x,m-y),
       'r2':lambda x,y:(m-x,m-y),'r1':lambda x,y:(m-y,x),'r3':lambda x,y:(y,m-x),
       'd':lambda x,y:(y,x),'a':lambda x,y:(m-y,m-x)}
    gens={'iden':[],'ort1':['v'],'ort2':['v','h'],'rot2':['r2'],'rot4':['r1'],
          'dia1':['d'],'dia2':['d','a'],'full':['r1','d']}[name]
    return [g[k] for k in gens]

def solve(name,n,timeout):
    pool=IDPool(); v=lambda x,y: pool.id((x,y))
    S=Cadical153()
    for x in range(n):
        for y in range(n): v(x,y)
    for f in syms(name,n):
        for x in range(n):
            for y in range(n):
                X,Y=f(x,y)
                S.add_clause([-v(x,y),v(X,Y)])
    def card(lits,k,eq):
        enc=(CardEnc.equals if eq else CardEnc.atmost)(lits=lits,bound=k,vpool=pool,encoding=EncType.seqcounter)
        for c in enc.clauses: S.add_clause(c)
    for i in range(n):
        card([v(i,j) for j in range(n)],2,True)
        card([v(j,i) for j in range(n)],2,True)
    for L in lines(n):
        if L[0][0]==L[1][0] or L[0][1]==L[1][1]: continue
        card([v(*p) for p in L],2,False)
    timer=threading.Timer(timeout,lambda:S.interrupt()); timer.start()
    r=S.solve_limited(expect_interrupt=True); timer.cancel()
    return r
if __name__=='__main__':
    name=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); to=float(sys.argv[4]) if len(sys.argv)>4 else 60
    for n in range(a,b+1):
        t=time.time(); r=solve(name,n,to)
        print(name,n,{True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r],f'{time.time()-t:.1f}s',flush=True)
