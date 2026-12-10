"""VISIONARY T036: full F_3[t] twin at k=3 (n=27), all F_3(t)-lines (line list built by CRAFTSMAN's
craftsman_T024_twin.py code, lines 1-61), with the symmetry S = -S instead of (0,0) in S (0 then cannot be in S).
usage: python3 visionary_T036_twinneg.py timeout"""
import sys
TO=sys.argv[1]; sys.argv=['x','3','3',TO]
src=open('craftsman_T024_twin.py').read().split('\n')
exec('\n'.join(src[:61]))
import threading
pool=IDPool(start_from=N+1); var=lambda c: c+1; cl=[]
for L in lines:
    if len(L)==n and (all(D[c][k:].tolist()==D[L[0]][k:].tolist() for c in L) or all(D[c][:k].tolist()==D[L[0]][:k].tolist() for c in L)):
        continue
    cl+=CardEnc.atmost(lits=[var(c) for c in L],bound=2,vpool=pool,encoding=EncType.seqcounter).clauses
for g in range(n):
    cl+=CardEnc.equals(lits=[var(f+n*g) for f in range(n)],bound=2,vpool=pool,encoding=EncType.seqcounter).clauses
for f in range(n):
    cl+=CardEnc.equals(lits=[var(f+n*g) for g in range(n)],bound=2,vpool=pool,encoding=EncType.seqcounter).clauses
negc=lambda c: int(((-D[c])%3)@W)
for c in range(N): cl.append([-var(c),var(negc(c))])
s=Cadical153(bootstrap_with=cl); tm=threading.Timer(float(TO),s.interrupt); tm.start()
r=s.solve_limited(expect_interrupt=True); tm.cancel()
print("full twin q=3 k=3 with S=-S:",{True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r],flush=True)
if r: print(sorted(x-1 for x in s.get_model() if 0<x<=N))
