# Scholar T018: do two modular hyperbolas (patched at row/col 0) satisfy ALL torus-line caps of C-059?
# S subset Z_p^2, 2 per row and column; for each torus line l (coset of index-p lattice L containing pZ^2),
# cap(l) = 2*|u|_1 (u = l1-shortest nonzero vector of L).  C-059: every no-3-in-line 2p-config obeys all caps.
# If a 2-regular S obeys all caps yet is NOT no-3-in-line in Z^2, torus-line info alone cannot prove Target for n=p.
import itertools, sys, random
def lattices(p):
    # directions: (1,a) for a in Z_p, and (0,1).  lattice L = {(x,y): y = a x mod p} or {x = 0 mod p}
    out=[]
    for a in range(p):
        best=min(abs(s)+abs(((a*s+p//2)%p)-p//2) for s in range(1,p))  # vectors (s, a s mod p centered)
        best=min(best,p)   # (0,p)
        out.append(('a',a,best))
    out.append(('v',None,1))
    return out
def maxexcess(S,p,lats):
    worst=-10**9;arg=None
    for kind,a,h in lats:
        cnt={}
        for (x,y) in S:
            key = (y-a*x)%p if kind=='a' else x%p
            cnt[key]=cnt.get(key,0)+1
        m=max(cnt.values())
        if m-2*h>worst: worst=m-2*h;arg=(kind,a,h,m)
    return worst,arg
def collinear_triples(S):
    S=list(S);T=0
    for i,j,k in itertools.combinations(range(len(S)),3):
        (a,b),(c,d),(e,f)=S[i],S[j],S[k]
        if (c-a)*(f-b)-(d-b)*(e-a)==0: T+=1
    return T
def build(p,c,x1,x2):
    inv=lambda z: pow(z,p-2,p)
    H1={(x,inv(x)) for x in range(1,p)}; H2={(x,c*inv(x)%p) for x in range(1,p)}
    if H1&H2: return None
    y1=inv(x1); y2=c*inv(x2)%p
    if x1==x2 or y1==y2: return None
    S=(H1|H2)-{(x1,y1),(x2,y2)}
    S|={(x1,0),(x2,0),(0,y1),(0,y2)}
    if len(S)!=2*p: return None
    from collections import Counter
    if set(Counter(x for x,_ in S).values())!={2} or set(Counter(y for _,y in S).values())!={2}: return None
    return S
random.seed(1)
for p in [11,13,17,19,23,29,31,37,41,43,47,53]:
    lats=lattices(p); found=None; tries=0
    for c in range(2,p):
        for x1 in range(1,p):
            for x2 in range(1,p):
                S=build(p,c,x1,x2)
                if S is None: continue
                tries+=1
                w,arg=maxexcess(S,p,lats)
                if w<=0: found=(c,x1,x2,w,arg);break
            if found: break
        if found: break
    if found:
        c,x1,x2,w,arg=found; S=build(p,c,x1,x2)
        print(f"p={p}: 2-regular two-hyperbola set obeying ALL torus caps: c={c},x1={x1},x2={x2}, max(count-cap)={w}; Euclidean collinear triples={collinear_triples(S)}",flush=True)
    else:
        print(f"p={p}: none found in {tries} patched sets",flush=True)
