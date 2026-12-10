# Structure of the HD extremals: for every cycle found (input: cycfind output), compute
# type (K,m), D, g=gcd(S,D)=|D|/b, x_min, X*(K,m) (rigorous max of x_min for the type), eta=x_min/X*,
# number of circuits (maximal runs of odd steps), cyclic balance of the parity word.
import sys, math
from fractions import Fraction
def word(n0,c):
    n=n0; w=[]; xs=[]
    while True:
        xs.append(n)
        if n&1: w.append(1); n=(3*n+c)//2
        else: w.append(0); n//=2
        if n==n0: break
    return w,xs
def balance(w):
    K=len(w); ww=w+w; best=0
    for L in range(1,K):
        s=sum(ww[:L]); mn=mx=s
        for i in range(1,K):
            s+=ww[i+L-1]-ww[i-1]; mn=min(mn,s); mx=max(mx,s)
        best=max(best,mx-mn)
    return best
def circuits(w):
    return sum(1 for i in range(len(w)) if w[i]==1 and w[i-1]==0)
def Xstar(K,m):
    d=K*math.log(2)-m*math.log(3)
    return (1/(3*(math.exp(d/m)-1)) if d>0 else 1/(3*(1-math.exp(d/m)))), d
rows=[]
seen=set()
for line in open(sys.argv[1]):
    p=line.split()
    if p[0]!='C' or p[7]!='1': continue
    b,s,n0,K,m=map(int,p[1:6])
    key=(b,s,n0)
    if key in seen: continue
    seen.add(key)
    rows.append((n0/b/b,b,s,n0,K,m))
rows.sort(reverse=True)
top=int(sys.argv[2]) if len(sys.argv)>2 else 30
print("ratio      b  sign   n_min   K   m   |D|/b=g      x_min    X*      eta   circ bal  word(from min)")
for r,b,s,n0,K,m in rows[:top]:
    w,xs=word(n0,s*b)
    D=abs(2**K-3**m); g=D//b; X,d=Xstar(K,m)
    ws=''.join(map(str,w))
    print(f"{r:7.3f} {b:6d} {s:+d} {n0:9d} {K:4d} {m:4d} {g:10d} {n0/b:9.2f} {X:8.1f} {n0/b/X:6.3f} {circuits(w):4d} {balance(w):3d}  {ws if len(ws)<=70 else ws[:67]+'...'}")
