# SKEPTIC T052: independent audit of (1) the peripheral clause of (I.4), (2) the equidistribution step of Theorem R.
import itertools, sympy as sp
from collections import Counter
from fractions import Fraction

# ---------- (1) peripheral clause: brute force over PGL(2,Z) with |entries|<=B ----------
def mm(A,B):
    return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
def det(A): return A[0]*A[3]-A[1]*A[2]
def inv(A):  # inverse in GL(2,Z): adj/det
    d=det(A); return (A[3]*d, -A[1]*d, -A[2]*d, A[0]*d)
def norm(A):  # PGL: identify A and -A
    return A if (A[0],A[1],A[2],A[3]) > (-A[0],-A[1],-A[2],-A[3]) else tuple(-x for x in A)
def mpow(A,k):
    R=(1,0,0,1); B=A if k>=0 else inv(A)
    for _ in range(abs(k)): R=mm(R,B)
    return R
def phi(P):  # (P mod 2, det P)
    return (tuple(x%2 for x in P), det(P))
def label(p):  # name an element of GL(2,F2) x {+-1} by its action type
    M,d = p
    I=(1,0,0,1)
    if M==I: return 'id' if d==1 else 'm'
    sq = tuple(x%2 for x in mm(M,M))
    if sq==I: return ('(ij)' if d==1 else '(ij)m')+str(M)
    return ('sigma' if d==1 else 'sigma*m')+str(M)
B=6
Ps=[P for P in itertools.product(range(-B,B+1),repeat=4) if det(P) in (1,-1)]
# parabolic generators of P Gamma(2) at the three cusp classes infinity, 0, 1
cusps = {'inf':(1,2,0,1), '0':(1,0,-2,1), '1':(-1,2,-2,3)}   # (z+2), z/(-2z+1), and conj of T^2 to fix 1
for name,Wp in cusps.items():
    assert det(Wp)==1 and all((x-y)%2==0 for x,y in zip(Wp,(1,0,0,1)))
    for j in (1,2,-3):
        W=mpow(Wp,j); Wi=inv(W)
        st=set()
        for P in Ps:
            Pi=inv(P); C=mm(mm(P,W),Pi)
            if norm(C)==norm(W): st.add((label(phi(P)),+1))
            if norm(C)==norm(Wi): st.add((label(phi(P)),-1))
        print('cusp',name,'j=',j,'Stab =',sorted(st))

# ---------- (2) equidistribution: per-irrep determinants, independent of the regular-rep code ----------
z=sp.symbols('z')
# G = S3 x Z2, x_o = (3-cycle, det -1), x_e = (transposition, det -1).
# 1-dim chars: (sgn^a)(det^b); x_o: sgn=+1, det=-1 ; x_e: sgn=-1, det=-1
dets=[]
for a in (0,1):
    for b in (0,1):
        co = (1)**a * (-1)**b; ce = (-1)**a * (-1)**b
        f = sp.factor((1-z**2) - z*co - z**2*ce); dets.append((f,1)); print('1-dim sgn^%d det^%d :'%(a,b), f)
# 2-dim irreps: standard rep of S3 (tensor det^b)
r3 = sp.Matrix([[0,-1],[1,-1]]); t = sp.Matrix([[0,1],[1,0]])   # integer standard rep of S3: 3-cycle r, transposition t, t r t = r^-1
assert t*r3*t == r3.inv() and r3**3 == sp.eye(2)
for b in (0,1):
    s = (-1)**b
    M = (1-z**2)*sp.eye(2) - z*s*r3 - z**2*s*t
    f = sp.factor(sp.simplify(sp.expand(M.det()))); dets.append((f,2)); print('2-dim std x det^%d :'%b, f)
prod = sp.factor(sp.prod([f**d for f,d in dets]))
print('product over irreps with multiplicity dim:', prod)
print('matches -(z-1)^8 (z+1)^8 (2z-1)(2z+1):', sp.simplify(prod - (-(z-1)**8*(z+1)**8*(2*z-1)*(2*z+1)))==0)

# exact counts using honest integer CF matrices reduced mod 2 (not the phi table)
def cf(a): return (a,1,1,0)
cnt={0:Counter({((1,0,0,1),1):1})}
for M in range(1,23):
    c=Counter()
    for a in range(1,M+1):
        x=cf(a)
        for (g,d),n in cnt[M-a].items():
            gm=mm(g,x); c[(tuple(v%2 for v in gm), d*det(x))]+=n
    cnt[M]=c
for M in (18,19,20,21,22):
    vals=cnt[M].values(); tgt=Fraction(2**(M-1),6)
    print(M,'states',len(cnt[M]),'max |count-2^(M-1)/6| =',float(max(abs(v-tgt) for v in vals)), 'total',sum(vals)==2**(M-1))
