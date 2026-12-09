"""SCHOLAR T013: check of the complexity criterion (Theorem S).
Claim: x=a/b in Z_(2). Let i<i' be the first repeat of a length-n factor in v(x) (i' minimal),
P=i'-i, W=v[i,i+P). Then |a_i D_W - b c_W| <= b*3^P*((3/2)^i(|x|+1)+1)   (bound B), and
if 2^(n+P) > that, x_i = r_W.  Hence: n > (log2(3)-1)*i' + log2(b(|x|+2)) forces eventual periodicity.
We test (1) bound B on every repeat found, (2) that when the criterion fires, x_i == c_W/D_W exactly,
(3) on Sturmian-shadowing rationals r_V (V = long Christoffel-type block), that the criterion never fires falsely.
"""
from fractions import Fraction as F
import math, random
def T(x):
    return x/2 if x.numerator%2==0 else (3*x+1)/2
def word(x,M):
    v=[];xs=[]
    for _ in range(M):
        xs.append(x); v.append(x.numerator%2); x=T(x)
    return v,xs
def cw(W):
    q=len(W); ones=[k for k,c in enumerate(W) if c]; m=len(ones)
    return 2**q-3**m, sum(3**(m-1-i)*2**k for i,k in enumerate(ones))
def first_repeat(v,n):
    seen={}
    for ip in range(len(v)-n+1):
        f=tuple(v[ip:ip+n])
        if f in seen: return seen[f],ip
        seen[f]=ip
    return None
L2_3=math.log2(3)
def test(x,M=500,nmax=150):
    v,xs=word(x,M); b=x.denominator; fires=0; bad=0
    for n in range(1,nmax):
        r=first_repeat(v,n)
        if r is None or r[1]+n>M: continue
        i,ip=r; P=ip-i; W=v[i:i+P]; D,c=cw(W)
        a_i=xs[i].numerator*(b//xs[i].denominator)
        lhs=abs(a_i*D-b*c)
        B=b*3**P*((F(3,2)**i)*(abs(x)+1)+1)
        if lhs>B: bad+=1
        crit = n > (L2_3-1)*ip + math.log2(b*(float(abs(x))+2))
        if crit:
            fires+=1
            if xs[i]!=F(c,D): bad+=1000
    return fires,bad
random.seed(1)
tot_f=tot_b=0
for _ in range(300):
    b=random.choice(range(1,200,2)); a=random.randint(-10**6,10**6)
    f,bd=test(F(a,b)); tot_f+=f; tot_b+=bd
print("random rationals: criterion fired",tot_f,"times; violations",tot_b)
# barrier: rationals r_V with V a prefix of a slope-theta Sturmian word (long Sturmian shadow)
th=math.log(2,3)
for q in [41,94,147,200,253,306,359,485]:
    for rho in [0.0,0.37]:
        V=[math.floor((k+1)*th+rho)-math.floor(k*th+rho) for k in range(q)]
        D,c=cw(V); x=F(c,D)
        f,bd=test(x,M=3*q+50,nmax=min(2*q,200))
        tot_b+=bd
        print(f"r_V q={q} rho={rho}: log2 height={math.log2(abs(D)):.0f}, fired {f}, violations {bd}")
print("TOTAL violations",tot_b)
