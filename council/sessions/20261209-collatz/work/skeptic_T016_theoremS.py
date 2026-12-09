"""SKEPTIC T016: audit of SCHOLAR's Theorem S (T014) and INTUITIONIST's score identity (T015), exact arithmetic.
(A) Step-by-step bounds of Theorem S on every maximal periodic window of 400 random rationals (long transients):
    |D_W|<=3^P, c_W<=2^(P-m)(3^m-2^m) (<3^P), |x_i|<=(3/2)^i(|x|+1)-1, |a_iD_W-bc_W| < b 3^P (3/2)^i (|x|+2).
(B) Intrinsic form S': if v[i,i+P+n) has period P, m=|W|_1, and 2^n >= b(|x_i|+1)(3/2)^m, then x_i=r_W.
(C) Observation-point identity (T015): N_s := a_s D_W - b c_W (window start s); shifting the start by B<=n inside the
    window, N_{s+B} = 3^{m_B} N_s / 2^B exactly, so the exact criterion |N|<2^{remaining length} never improves.
(D) T015 score: F = L - max(P, m log2 3) - max(0, m_s log2 3 - s). Does F > log2(b max(|x|,1)) + c alone certify?
    Report the largest F among windows where the certificate FAILS (x_s != r_W), and the log terms there.
(E) Theorem S itself with true prefix complexity p(n) of the computed prefix (p computed on v[0,M)).
"""
from fractions import Fraction as Fr
import math, random
L3=math.log2(3)
def T(x): return x/2 if x.numerator%2==0 else (3*x+1)/2
def orbit(x,M):
    v=[];xs=[]
    for _ in range(M): xs.append(x); v.append(x.numerator%2); x=T(x)
    return v,xs
def cw(W):
    q=len(W); ones=[k for k,c in enumerate(W) if c]; m=len(ones)
    return 2**q-3**m, sum(3**(m-1-i)*2**k for i,k in enumerate(ones)), m
def windows(v):
    M=len(v)
    for P in range(1,M//2):
        k=0
        while k+P<M:
            if v[k]==v[k+P]:
                s=k
                while k+P<M and v[k]==v[k+P]: k+=1
                yield s,P,(k-s)   # window [s,s+P+n) of period P (maximal, or truncated at M: still a valid periodic window)
            else: k+=1
random.seed(16)
stats=dict(win=0,A_bad=0,B_fire=0,B_bad=0,C_bad=0,C_n=0,E_fire=0,E_bad=0)
worstD=(-1e9,None); minslackB=1e9
for trial in range(400):
    b=random.choice(range(1,400,2)); a=random.choice([random.randint(-10**4,10**4),random.randint(-10**12,10**12)])
    x=Fr(a,b); b=x.denominator
    M=200
    v,xs=orbit(x,M)
    for s,P,n in windows(v):
        stats['win']+=1
        W=v[s:s+P]; D,c,m=cw(W); a_s=xs[s].numerator*(b//xs[s].denominator); Ns=a_s*D-b*c
        # (A)
        ok = abs(D)<=3**P and c<=2**(P-m)*(3**m-2**m) and abs(xs[s])<=Fr(3,2)**s*(abs(x)+1)-1 \
             and abs(Ns) < b*3**P*Fr(3,2)**s*(abs(x)+2)
        if not ok: stats['A_bad']+=1
        # (B)
        if 2**n >= b*(abs(xs[s])+1)*Fr(3,2)**m:
            stats['B_fire']+=1
            if xs[s]!=Fr(c,D): stats['B_bad']+=1
        # (C)
        for B in (1,2,min(5,n),n//2):
            if B<1 or B>n: continue
            W2=v[s+B:s+B+P]; D2,c2,m2=cw(W2); a2=xs[s+B].numerator*(b//xs[s+B].denominator); N2=a2*D2-b*c2
            mB=sum(v[s:s+B]); stats['C_n']+=1
            if D2!=D or N2*2**B!=3**mB*Ns: stats['C_bad']+=1
        # (D)
        if xs[s]!=Fr(c,D):
            F=(P+n)-max(P,m*L3)-max(0,sum(v[:s])*L3-s)
            excess=F-math.log2(b*max(abs(float(x)),1))
            if excess>worstD[0]: worstD=(excess,(a,b,s,P,n,m,round(F,2)))
    # (E) Theorem S with p(n) of the prefix
    for nn in range(1,90):
        facs=set(tuple(v[k:k+nn]) for k in range(M-nn+1)); p=len(facs)
        if p+nn>M: break
        if nn > (L3-1)*p + math.log2(b*(abs(float(x))+2)):
            stats['E_fire']+=1
            seen={}
            for k in range(p+1):
                f=tuple(v[k:k+nn])
                if f in seen: i,ip=seen[f],k; break
                seen[f]=k
            W=v[i:ip]; D,c,m=cw(W)
            if xs[i]!=Fr(c,D): stats['E_bad']+=1
print(stats)
print("(D) largest  F - log2(b max(|x|,1))  among windows where the certificate is FALSE:",round(worstD[0],2),"case (a,b,s,P,n,m,F)=",worstD[1])
