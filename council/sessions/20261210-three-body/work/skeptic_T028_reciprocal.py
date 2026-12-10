# SKEPTIC T028: (a) which of Sarnak's involutions fixes the class of a reversible (Euler-slice) orbit?
#   cutting word w (cyclic L/R word = PSL(2,Z) hyperbolic class). In SL(2,Z): A^{-1} ~ A^T, and (word)^T = reverse(swapLR(word)).
#   reciprocal (Sarnak phi_R):  w ~ reverse(swapLR(w));  phi_A ("inert" type): w ~ reverse(w);  ambiguous (phi_w): w ~ swapLR(w).
# (b) the T2 parity rule at the reduced level, tested on random raw sequences c = a pi(a) [pi^2(a)] with stutters.
import sys, random
def red(seq):
    s=list(seq); ch=True
    while ch and len(s)>1:
        ch=False
        for i in range(len(s)):
            j=(i+1)%len(s)
            if s[i]==s[j]:
                s=[x for k,x in enumerate(s) if k not in (i,j)]; ch=True; break
    return s
def cut(s):
    n=len(s); return ''.join('L' if (((s[(i+1)%n]-s[i])%3==1)==(i%2==0)) else 'R' for i in range(n))
def cyc_eq(u,v): return len(u)==len(v) and v in u+u
sw=lambda w: w.translate(str.maketrans('LR','RL'))
def props(s):
    w=cut(s); return cyc_eq(w,sw(w)[::-1]), cyc_eq(w,w[::-1]), cyc_eq(w,sw(w))
D='/tmp/sofia'
nums=[l.split() for l in open(D+'/e_100_12431.txt') if l.strip()]
syz=[l.split() for l in open(D+'/e_syz_12431.txt') if l.strip()]
from collections import Counter
C=Counter(); seen=set()
for (vx,vy,T,Ts),(st,cnt) in zip(nums,syz):
    raw=[int(c) for c in st]
    if not(raw[0]==raw[-1] and len(raw)-1==int(cnt)): continue
    s=red(raw[:-1])
    if len(s)<2 or Ts[:20] in seen: continue
    seen.add(Ts[:20])
    if len(set(cut(s)))<2: C['peripheral/parabolic']+=1; continue
    C[props(s)]+=1
print("Euler set (reversor (12) o point reflection), classes by (reciprocal, phiA-inert, ambiguous):")
for k,v in sorted(C.items(),key=lambda kv:-kv[1]): print("  ",k,v)
# (b)
random.seed(3); bad=0; tested=0
for trial in range(20000):
    d=random.choice([2,3])
    if d==3: pi=random.choice([lambda j:(j+1)%3, lambda j:(j+2)%3]); chi_par=0  # 3-cycle, rho in SO(2): chi=+1
    else:
        kind=random.choice(['id','tr'])
        mm=random.randrange(3)
        pi=(lambda j:j) if kind=='id' else (lambda j,mm=mm:(2*mm-j)%3)
    L=random.randrange(1,9)
    a=[random.randrange(3) for _ in range(L)]
    c=list(a)
    for k in range(1,d):
        c+= [ (pi if k==1 else (lambda j:pi(pi(j))))(x) for x in a]
    # raw sequence must alternate hemispheres: total length even
    if len(c)%2: continue
    chi=(-1)**L                                        # (-1)^{N/d}=chi at raw level (exact)
    if d==2 and kind=='id' and chi==1: continue       # B2c: not a minimal-period symmetry
    s=red(c); n=len(s)
    if n==0 or n%d: 
        if n: bad+=1; print("n not divisible", c, s)
        continue
    tested+=1
    ok=any(all(s[(i+r+n//d)%n]==pi(s[(i+r)%n]) for i in range(n)) for r in range(n))
    if not ok or (-1)**(n//d)!=chi: bad+=1; print("VIOLATION", d, c, s, chi)
print(f"(b) reduced-level rule s_(i+n/d)=pi(s_i), (-1)^(n/d)=chi: {tested} random raw symmetric sequences, {bad} violations")
# (c) reversors in general: raw cyclic c (length N even) with c_{r-i} = pi(c_i); crossing directions force
#     (-1)^r = -chi, chi = det(rho) sgn(pi).  Prediction: det(rho)=+1 => reciprocal (phi_R); det(rho)=-1 => phi_A.
random.seed(5); tab=Counter()
for trial in range(40000):
    kind=random.choice(['id','tr']); mm=random.randrange(3)
    pi=(lambda j:j) if kind=='id' else (lambda j,mm=mm:(2*mm-j)%3)
    sgn=1 if kind=='id' else -1
    N=2*random.randrange(2,12); r=random.randrange(N)
    c=[None]*N; okc=True
    for i in range(N):
        j=(r-i)%N
        if c[i] is not None: continue
        if j==i:
            c[i]=random.choice([x for x in range(3) if pi(x)==x])
        else:
            c[i]=random.randrange(3); c[j]=pi(c[i])
    chi=-(-1)**r; detrho=chi*sgn
    s=red(c)
    if len(s)<2 or len(set(cut(s)))<2: continue
    R_,A_,W_=props(s)
    tab[(detrho, R_, A_)]+=1
print("(c) random reversible raw sequences: (det rho, reciprocal, phiA) -> count")
for k,v in sorted(tab.items()): print("  ",k,v)
