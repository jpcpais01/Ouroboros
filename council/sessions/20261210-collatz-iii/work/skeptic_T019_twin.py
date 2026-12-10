# Independent re-check of VISIONARY T018 twin data at N=2^20.
# 3x-1 (T(x)=(3x-1)/2 odd, x/2 even) on 1..N: class = min of the cycle reached.
# 3x+5 on n with 5 not dividing n: class = min of cycle reached.
# Also: no balanced merge of N, N+c in 3x+5 unless 5|c (checked over N<2^14, c=1..9, k<=40).
import sys
sys.setrecursionlimit(10000)
def run(d, N, skip5):
    T=lambda x: (3*x+d)//2 if x&1 else x//2
    cls={}
    def get(n):
        path=[];seen={}
        x=n
        while x not in cls and x not in seen:
            seen[x]=len(path); path.append(x); x=T(x)
        if x in cls: c=cls[x]
        else: c=min(path[seen[x]:])
        for y in path: cls[y]=c
        return c
    lab=[None]*(N+2)
    for n in range(1,N+2):
        if skip5 and n%5==0: continue
        lab[n]=get(n)
    return lab
N=1<<20
for d,skip5 in ((-1,False),(5,True)):
    lab=run(d,N,skip5)
    from collections import Counter
    v=[lab[n] for n in range(1,N+1) if lab[n] is not None]
    C=Counter(v); tot=len(v)
    sh={k:C[k]/tot for k in sorted(C)}
    pairs=[(lab[n],lab[n+1]) for n in range(1,N+1) if lab[n] is not None and lab[n+1] is not None]
    agree=sum(a==b for a,b in pairs)/len(pairs)
    print(f"3x{d:+d}: shares {{{', '.join(f'{k}:{s:.4f}' for k,s in sh.items())}}}  P(same class N,N+1)={agree:.4f}  sum eta^2={sum(s*s for s in sh.values()):.4f}")
# balanced merging in 3x+5
T5=lambda x: (3*x+5)//2 if x&1 else x//2
bad=0
for c in range(1,10):
    cnt=0
    for n in range(1,1<<14):
        a,b,ma,mb=n,n+c,0,0
        for k in range(41):
            if a==b and ma==mb: cnt+=1; break
            ma+=a&1; mb+=b&1; a=T5(a); b=T5(b)
    print(f"3x+5 balanced merges of (N,N+{c}) by k<=40 over N<2^14: {cnt}")
