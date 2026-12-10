# VISIONARY T017: coset search in the F_q[t] twin for general prime q:
# S = R + H, H = {(a, phi(a)) : deg a < k-1} with phi F_q-linear, |R| = 2q. usage: python3 ... q k trials seed
import sys, random, itertools, numpy as np
q=int(sys.argv[1]); k=int(sys.argv[2]); T=int(sys.argv[3]); random.seed(int(sys.argv[4])); n=q**k
def dig(x): return [(x//q**i)%q for i in range(k)]
def num(d): return sum(int(c)*q**i for i,c in enumerate(d))
D=np.array([dig(x) for x in range(n)])           # digits of every element
def collinear_count(P):
    P=np.array(P); m=len(P)
    I,J,K=np.array(list(itertools.combinations(range(m),3))).T
    a=(D[P[J,0]]-D[P[I,0]])%q; b=(D[P[K,1]]-D[P[I,1]])%q; c=(D[P[J,1]]-D[P[I,1]])%q; d=(D[P[K,0]]-D[P[I,0]])%q
    r=np.zeros((len(I),2*k-1),dtype=np.int64)
    for i in range(k):
        for j in range(k): r[:,i+j]+=a[:,i]*b[:,j]-c[:,i]*d[:,j]
    return int(((r%q)==0).all(axis=1).sum())
A=list(range(q**(k-1)))                          # polynomials of degree < k-1
found=0
for t in range(T):
    basis=[dig(random.randrange(1,n)) for _ in range(k-1)]
    def phi(a):
        da=dig(a); return num([(sum(da[i]*basis[i][j] for i in range(k-1)))%q for j in range(k)])
    img=sorted({phi(a) for a in A})
    if len(img)!=len(A): continue
    Bset=set(img)
    # coset representatives of A (in first coord) and of B=img (second coord): need each coset hit twice by R
    cosA=[c*q**(k-1) for c in range(q)]          # A has index q: cosets = top digit
    # cosets of B: find q representatives
    reps=[]; cov=set()
    for x in range(n):
        if x not in cov:
            reps.append(x); cov|={num([(u+v)%q for u,v in zip(dig(x),dig(b))]) for b in img}
    r1=[c+random.randrange(q**(k-1)) for c in cosA for _ in range(2)]
    r2=[num([(u+v)%q for u,v in zip(dig(r),dig(random.choice(img)))]) for r in reps for _ in range(2)]
    random.shuffle(r2)
    S=set()
    for x0,y0 in zip(r1,r2):
        for a in A:
            S.add((num([(u+v)%q for u,v in zip(dig(x0),dig(a))]), num([(u+v)%q for u,v in zip(dig(y0),dig(phi(a)))])))
    if len(S)!=2*n: continue
    rows=np.bincount([y for x,y in S],minlength=n); cols=np.bincount([x for x,y in S],minlength=n)
    if rows.max()!=2 or cols.max()!=2: continue
    if collinear_count(sorted(S))==0:
        found+=1; print("FOUND q",q,"k",k,"trial",t,"S=",sorted(S)); break
print("q",q,"k",k,"trials",T,"found",found)
