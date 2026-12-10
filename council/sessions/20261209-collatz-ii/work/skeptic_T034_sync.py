# SKEPTIC T034: independent checks of Scholar T033 Prop B / SW (C-020).
import sys
def T(n): return n//2 if n%2==0 else (3*n+1)//2
def TK(n,K):
    m=0
    for _ in range(K):
        if n%2: m+=1
        n=T(n)
    return n,m
# (a) Scholar's record window
s,H,K=98041684,98,87
res={TK(s+r,K) for r in range(H)}
print("(a) record window [98041684,+98): distinct (T^87, m) =",res)
# (b) my own search for synchronous windows: for each s, K = first common time of s,s+1 with equal m
def meet(a,b,Kmax=400):
    x,y,ma,mb=a,b,0,0
    for k in range(1,Kmax+1):
        if x%2: ma+=1
        if y%2: mb+=1
        x,y=T(x),T(y)
        if x==y: return k,ma,mb,x
    return None
# (c) claim: first meeting of n,n+1 is simultaneous with equal m? and merge point = 2 mod 3
bad_m=0; bad3=0; tot=0
for n in range(2,200000):
    r=meet(n,n+1)
    if r is None: continue
    tot+=1
    k,ma,mb,z=r
    if ma!=mb: bad_m+=1
    if z%3!=2: bad3+=1
print(f"(c) n in [2,2e5): pairs meeting (same time) {tot}; with unequal odd counts {bad_m}; first merge point not 2 mod 3: {bad3}")
# (d) independent lift: pick a window of length H>=10 below 1e5, lift into B(y) for y=5,11,13 and to a deep ray point
def longest(X):
    best=(0,0); n=1; 
    run_start=1; 
    prev=None; cur=1
    for n in range(1,X):
        r=meet(n,n+1)
        if r and r[1]==r[2]:
            # need all adjacent pairs to share the same (K,m,z) -> compare with previous pair's K
            if prev and prev[0]==r[0] and prev[3]==r[3]: cur+=1
            else: cur=2; run_start=n
            if cur>best[0]: best=(cur,run_start,r)
            prev=r
        else: prev=None; cur=1
    return best
H,s0,(K,m,_,z)=longest(20000)
# K from pair meeting may be < common K needed; use T^K for that K
vals={TK(s0+r,K) for r in range(H)}
print(f"(d) my longest window below 2e4: [{s0},+{H}) K={K} m={m} z={z}; T^K values {vals}")
def lift_check(s0,H,K,m,z,y):
    M=3**m; j=0
    while True:
        if (pow(2,j,M)*y - z) % M ==0 and 2**j*y>=z: break
        j+=1
    t=(2**j*y-z)//M
    ok=0
    for r in range(H):
        n=s0+r+2**K*t
        x=n; steps=0
        while x!=y and steps<5*j+40*K+10000:
            x=T(x); steps+=1
        ok+= (x==y)
    return j,ok
for y in [5,11,13,17,23,1]:
    j,ok=lift_check(s0,H,K,m,z,y)
    print(f"    lift into B({y}): j={j}, {ok}/{H} elements reach {y}")
# (e) z = 0 mod 3 forces m = 0 (T(n)=0 mod 3 iff n even and n=0 mod 3), so Prop B needs no merge argument
viol=sum(1 for n in range(1,100000) for K in range(0,31) if (lambda zm: zm[0]%3==0 and zm[1]>0)(TK(n,K)))
print("(e) n<1e5, K<=30: cases T^K n = 0 mod 3 with m>=1:", viol)
# (f) corrected run criterion (my (d) wrongly demanded equal FIRST meeting time/point for adjacent pairs).
# Window synchronous <=> every adjacent pair meets simultaneously with equal odd counts (then take K = max).
def longest2(X):
    best=(0,0); cur=1; start=1
    for n in range(1,X):
        r=meet(n,n+1,2000)
        if r and r[1]==r[2]:
            if cur==1: start=n
            cur+=1
            if cur>best[0]: best=(cur,start)
        else: cur=1
    return best
for X in [10**4,10**5,10**6]:
    H,s0=longest2(X)
    K=max(meet(n,n+1,2000)[0] for n in range(s0,s0+H-1))
    vals={TK(s0+r,K) for r in range(H)}
    print(f"(f) X={X}: longest synchronous window [{s0},+{H}) ; common (T^K, m) at K={K}: {vals}")
