# VISIONARY T017: the function-field twin of no-three-in-line.
# Box B_k = {(f,g): f,g in F_q[t], deg < k}, n = q^k "columns"/"rows" (row = fixed g, column = fixed f).
# Lines = lines of F_q(t)^2; line ∩ box = P + {c*u : deg c < k - deg u} (u primitive), an F_q-affine subspace.
# Question: is there S ⊂ B_k with exactly 2 per row and per column and <=2 on every F_q(t)-line?
# usage: python3 visionary_T017_twin.py q k timeout_seconds [count_mode]
import sys, itertools, threading, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
q=int(sys.argv[1]); k=int(sys.argv[2]); TO=float(sys.argv[3])
n=q**k
# polynomials over F_q as tuples of coefficients (low degree first), length k (or less)
def toint(c): return sum(ci*q**i for i,ci in enumerate(c))
def topoly(x,L):
    c=[]; 
    for _ in range(L): c.append(x%q); x//=q
    return c
def deg(c):
    for i in range(len(c)-1,-1,-1):
        if c[i]%q: return i
    return -1
def pmul(a,b,L):
    r=[0]*L
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj and i+j<L: r[i+j]=(r[i+j]+ai*bj)%q
    return r
def padd(a,b): return [(x+y)%q for x,y in zip(a,b)]
def pgcd(a,b):
    a=a[:]; b=b[:]
    while deg(b)>=0:
        # a mod b
        db=deg(b); inv=pow(b[db],q-2,q)
        while deg(a)>=db:
            da=deg(a); f=(a[da]*inv)%q; s=da-db
            for i in range(db+1): a[i+s]=(a[i+s]-f*b[i])%q
        a,b=b,a
    return a
# primitive directions u=(a,b), normalized (leading nonzero coefficient of the first nonzero comp... use canonical set)
lines=set()
seen_dirs=set()
for e in range(0,k-1):   # lines with >= q^(k-e) >= q points; need >=3 points => q^(k-e)>=3
    if q**(k-e)<3: continue
    for A in range(q**(e+1)):
        for B in range(q**(e+1)):
            a=topoly(A,e+1); b=topoly(B,e+1)
            if max(deg(a),deg(b))!=e: continue
            g=pgcd(a+[0],b+[0])
            if deg(g)!=0: continue
            # normalize by scalar: make the first nonzero coefficient (of a, then b, at top degree) equal 1
            lead=(a[e] if a[e] else b[e]); inv=pow(lead,q-2,q)
            an=tuple((x*inv)%q for x in a); bn=tuple((x*inv)%q for x in b)
            if (an,bn) in seen_dirs: continue
            seen_dirs.add((an,bn))
            V=[]
            for C in range(q**(k-e)):
                c=topoly(C,k-e)
                V.append((toint(pmul(c,list(an),k)),toint(pmul(c,list(bn),k))))
            covered=set()
            for F in range(n):
                for G in range(n):
                    if (F,G) in covered: continue
                    P=topoly(F,k); Q=topoly(G,k)
                    L=frozenset((toint(padd(P,topoly(x,k))),toint(padd(Q,topoly(y,k)))) for x,y in V)
                    covered|=L
                    lines.add(L)
rowsdirs=[L for L in lines if len(L)==n]
print(f"q={q} k={k} n={n}: directions {len(seen_dirs)}, lines with >=3 pts {len(lines)}, full-length lines {len(rowsdirs)}",flush=True)
pool=IDPool(); v=lambda x,y: pool.id((x,y))
for x in range(n):
    for y in range(n): v(x,y)
cl=[]
def card(lits,bd,eq):
    enc=(CardEnc.equals if eq else CardEnc.atmost)(lits=lits,bound=bd,vpool=pool,encoding=EncType.seqcounter)
    cl.extend(enc.clauses)
for i in range(n):
    card([v(i,j) for j in range(n)],2,True); card([v(j,i) for j in range(n)],2,True)
for L in lines: card([v(*p) for p in L],2,False)
# symmetry break: translations act; fix (0,0) in S
cl.append([v(0,0)])
S=Cadical153(bootstrap_with=cl)
timer=threading.Timer(TO,lambda:S.interrupt()); timer.start(); t0=time.time()
r=S.solve_limited(expect_interrupt=True); timer.cancel()
print("result:",{True:"SAT",False:"UNSAT",None:"TIMEOUT"}[r], f"({time.time()-t0:.1f}s)")
if r:
    m=set(S.get_model()); pts=[(x,y) for x in range(n) for y in range(n) if v(x,y) in m]
    print("points:",pts)
