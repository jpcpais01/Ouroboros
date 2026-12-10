"""SKEPTIC T027: independent audit of CRAFTSMAN T026 (q=3 twin).
Collinearity is tested by the 2x2 determinant over F_q[t] (no line enumeration at all):
P,Q,R collinear iff det(Q-P, R-P) = 0 in F_q[t].  Exhaustive DFS row by row (2 per row, <=2 per column,
no collinear triple), no symmetry breaking.  Controls: integer grid (same DFS, integer det), q=2 twin.
usage: python3 skeptic_T027_twinaudit.py"""
import sys, itertools, time
def polys(q,k): return [tuple((c//q**i)%q for i in range(k)) for c in range(q**k)]
def pmul(a,b,q):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%q
    return r
def psub(a,b,q): return tuple((x-y)%q for x,y in zip(a,b))
def det_zero_ff(P,Q,R,q):
    (f1,g1),(f2,g2)=( (psub(Q[0],P[0],q),psub(Q[1],P[1],q)), (psub(R[0],P[0],q),psub(R[1],P[1],q)) )
    a=pmul(f1,g2,q); b=pmul(g1,f2,q)
    return all((x-y)%q==0 for x,y in zip(a,b))
def build(n, coll):
    cells=[(x,y) for y in range(n) for x in range(n)]   # index = x + n*y ; row = y
    idx={c:i for i,c in enumerate(cells)}
    N=n*n; pairmask={}
    for i in range(N):
        for j in range(i+1,N):
            m=0
            for l in range(N):
                if l!=i and l!=j and coll(i,j,l): m|=1<<l
            pairmask[(i,j)]=m
    return pairmask
def search(n, pairmask, find_all=False, limit=None):
    sols=[]; nodes=[0]
    def rec(y, S, colcnt, forb):
        nodes[0]+=1
        if y==n:
            sols.append(list(S)); return not find_all
        for a,b in itertools.combinations(range(n),2):
            if colcnt[a]>=2 or colcnt[b]>=2: continue
            ca=a+n*y; cb=b+n*y
            if (forb>>ca)&1 or (forb>>cb)&1: continue
            # add ca
            f=forb
            for s in S: f|=pairmask[(min(s,ca),max(s,ca))]
            if (f>>cb)&1: continue
            S.append(ca)
            for s in S[:-1]: f|=pairmask[(min(s,cb),max(s,cb))]
            S.append(cb); colcnt[a]+=1; colcnt[b]+=1
            if rec(y+1,S,colcnt,f): return True
            S.pop(); S.pop(); colcnt[a]-=1; colcnt[b]-=1
        return False
    rec(0,[],[0]*n,0)
    return sols, nodes[0]
def twin(q,k):
    n=q**k; P=polys(q,k); cells=[(P[x],P[y]) for y in range(n) for x in range(n)]
    return n, build(n, lambda i,j,l: det_zero_ff(cells[i],cells[j],cells[l],q))
def integer(n):
    cells=[(x,y) for y in range(n) for x in range(n)]
    def c(i,j,l):
        (a,b),(c1,d),(e,f)=cells[i],cells[j],cells[l]
        return (c1-a)*(f-b)==(d-b)*(e-a)
    return n, build(n,c)
if __name__=="__main__":
    for label,(n,pm) in [("integer n=9",integer(9)),("twin q=2 k=3 (n=8)",twin(2,3)),("twin q=3 k=1 (n=3)",twin(3,1)),("twin q=3 k=2 (n=9)",twin(3,2))]:
        t=time.time(); sols,nodes=search(n,pm)
        print(f"{label}: {'SAT' if sols else 'UNSAT'}  nodes={nodes}  {time.time()-t:.1f}s", (sols[0] if sols else ''),flush=True)
    # the T017 'solution' at q=3,k=2: count collinear triples by the determinant test
    import ast,re
    txt=open(sys.argv[1]).read() if len(sys.argv)>1 else ''
    m=re.search(r"points:\s*(\[.*\])",txt)
    if m:
        pts=ast.literal_eval(m.group(1)); q,k=3,2; n=9; P=polys(q,k)
        cp=[(P[x],P[y]) for (x,y) in pts]
        T=sum(det_zero_ff(a,b,c,q) for a,b,c in itertools.combinations(cp,3))
        rows=[sum(1 for (x,y) in pts if y==r) for r in range(n)]; cols=[sum(1 for (x,y) in pts if x==r) for r in range(n)]
        print("T017 q=3 n=9 'solution':",len(pts),"points, rows",rows,"cols",cols,"collinear triples (det test):",T)
